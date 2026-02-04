import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


class TestHealth:
    """تست‌های سلامتی سرور"""
    
    def test_api_startup(self):
        """بررسی اینکه API راه‌اندازی شود"""
        # اگر مدل بارگذاری شده باشد، باید 200 جواب بدهد
        # اگر نه، باید 503 جواب بدهد
        response = client.post(
            "/api/v1/generate_response",
            json={
                "product_context": "محصول تست",
                "user_comment": "نظر تست"
            }
        )
        # بررسی اینکه جواب یا 200 یا 503 باشد
        assert response.status_code in [200, 503]


class TestEndpoints:
    """تست‌های endpoint‌های API"""
    
    def test_generate_response_structure(self):
        """بررسی ساختار جواب API"""
        response = client.post(
            "/api/v1/generate_response",
            json={
                "product_context": "لپ‌تاپ با پردازنده Intel i7",
                "user_comment": "آیا برای برنامه‌نویسی خوبه؟"
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            assert "reply_text" in data
            assert isinstance(data["reply_text"], str)
    
    def test_invalid_request_missing_field(self):
        """بررسی تعامل با درخواست نامعتبر"""
        response = client.post(
            "/api/v1/generate_response",
            json={
                "product_context": "محصول"
                # user_comment مفقود است
            }
        )
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_invalid_request_empty_body(self):
        """بررسی تعامل با body خالی"""
        response = client.post(
            "/api/v1/generate_response",
            json={}
        )
        assert response.status_code == 422


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
