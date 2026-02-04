import os
import asyncio
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from dotenv import load_dotenv
#--------------------------loading env variables--------------------------#
load_dotenv()
#--------------------------config variables--------------------------#
HOST_NAME = os.getenv("FASTAPI_HOST", "0.0.0.0")
HOST_PORT = int(os.getenv("FASTAPI_PORT", 8000))
LLAMA_MODEL_ID = os.getenv("LLAMA_MODEL_ID", "NousResearch/Llama-2-7b-chat-hf")
#--------------------------FastAPI app initialization--------------------------#
app = FastAPI(title="Context aware LLM API", version="1.0.0")
tokenizer = None
model = None

class CommentRequest(BaseModel):
    product_context: str  
    user_comment: str
    
@app.on_event("startup")
async def startup_event():
    global tokenizer, model
    print(f"Starting up and loading model: {LLAMA_MODEL_ID}...")
    try:
        tokenizer = AutoTokenizer.from_pretrained(LLAMA_MODEL_ID)
        model = AutoModelForCausalLM.from_pretrained(LLAMA_MODEL_ID, torch_dtype=torch.float16, device_map="auto")
        model.eval()
        print("Model loaded successfully.")
        
    except Exception as e:
        print(f"Error loading model: {e}")
        tokenizer = None
        model = None
        
def create_chat_message(context: str, comment: str) -> list:
    system_instruction = (
        "شما یک دستیار متخصص، حرفه ای و دوستانه خدمات مشتریان تجارت الکترونیک هستید. "
        "وظیفه شما این است که پاسخی مختصر و مفید به کامنت کاربر ارائه دهید. "
        "پاسخ شما باید صرفاً بر اساس 'متن محصول' ارائه شده باشد و نباید اطلاعاتی اختراع کنید. "
        "لطفاً پاسخ را به زبان فارسی ارائه دهید.\n\n"
        f"متن محصول:\n{context}"
    )
    
    user_query = (
        f"کامنت کاربر:\n{comment}\n\n"
        "لطفاً پاسخ مختصر و مفید خود را فقط بر اساس متن محصول فوق ارائه دهید."
    )
    
    messages = [
        {"role": "system", "content": system_instruction},
        {"role": "user", "content": user_query},
    ]
    
    return messages

def run_inference(messages: list) -> str:
    if tokenizer is None or model is None:
        raise RuntimeError("Model is not loaded.")
    
    chat_text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    input_ids = tokenizer(chat_text, return_tensors="pt").input_ids.to(model.device)
    
    terminators = [
        tokenizer.eos_token_id,
        tokenizer.convert_tokens_to_ids("<|eot_id|>") if "<|eot_id|>" in tokenizer.get_vocab() else tokenizer.eos_token_id
    ]
    
    with torch.no_grad():
        outputs = model.generate(
            input_ids,
            max_new_tokens=256,
            eos_token_id=terminators,
            do_sample=True,
            temperature=0.6,
            top_p=0.9,
        )
        
    response_tokens = outputs[0][input_ids.shape[-1]:]
    generated_text = tokenizer.decode(response_tokens, skip_special_tokens=True)
    
    return generated_text

@app.post("/api/v1/generate_response", response_model=dict)
async def generate_comment_response(request: CommentRequest):
    if model is None or tokenizer is None:
        raise HTTPException(
            status_code=503, 
            detail="Service Unavailable: LLM Model is still loading or failed to initialize."
        )
        
    messages = create_chat_message(request.product_context, request.user_comment)
    try:
        generated_response = await asyncio.to_thread(run_inference, messages)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        print(f"Inference Error: {e}")
        raise HTTPException(status_code=500, detail="LLM inference failed due to an internal error.")
    
    return {"reply_text":generated_response.strip()}
    
        
    
