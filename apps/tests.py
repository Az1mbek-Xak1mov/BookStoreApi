
import pytest
from django.contrib.auth.models import User

from apps.models import Category, Book, DeleteUser,User,Network,Order,OrderItem
from rest_framework.test import APIClient


class TestCategory:
    @pytest.fixture
    def api_client(self, db):       # note the `db` fixture for database access
        user = User.objects.create(username="admin",chat_id=1)
        user.save()
        Category.objects.create(name="Book", owner=user)
        Category.objects.create(name="Texnika", owner=user)
        Category.objects.create(name="Home", owner=user)

        client = APIClient()
        client.force_authenticate(user=user)
        return client


    @pytest.mark.django_db
    def test_category_create(self, api_client: APIClient):
        url = '/api/v1/category/'  # use relative URL if you’ve set your test host
        response1 = api_client.post(url, data={"name": "NewCat", "owner_id": api_client.handler._force_user.chat_id})
        assert response1.status_code == 201

        assert response1.json().get("chat_id") == 4


    @pytest.mark.django_db
    def test_category_list(self, api_client: APIClient):
        url = 'http://127.0.0.1:8000/api/v1/category'
        response = api_client.get(url)
        assert response.status_code == 200
        assert len(response.json()) == 3


    @pytest.mark.django_db
    def test_category_delete(self, api_client: APIClient):
        login_url = 'http://localhost:8000/api/v1/login'
        response = api_client.post(login_url , data={"username": "admin" , "password":1})
        assert response.status_code == 200
        assert "access" in response.json().keys()
        access_token = response.json().get('access')


        url = 'http://localhost:8000/api/v1/category/delete/2'
        response = api_client.delete(url , headers={"Authorization" : f"Bearer {access_token}"})
        assert response.status_code == 204
        url = 'http://localhost:8000/api/v1/category/list'
        response = api_client.get(url)
        assert response.status_code == 200
        assert len(response.json()) == 2
        obj = DeleteUser.objects.filter(user_id=2)
        assert obj.exists() and obj.first().user_id == 2

    @pytest.mark.django_db
    def test_category_put(self, api_client: APIClient):
        url = 'http://localhost:8000/api/v1/category/update/3'
        response1 = api_client.put(url)
        response2 = api_client.put(url , data={"name" : "Home2","owner_id":1})
        assert response1.status_code == 400
        assert response1.json().get("name") == ["This field is required."]
        assert response2.status_code == 200
        assert response2.json().get("id") == 3
        assert response2.json().get("name") == "Home2"

    @pytest.mark.django_db
    def test_category_patch(self, api_client: APIClient):
        url = 'http://localhost:8000/api/v1/category/update/3'
        response1 = api_client.patch(url)
        response2 = api_client.patch(url, data={"name": "Home2","owner_id":1})
        assert response1.status_code == 200
        assert response1.json().get("id") == 3
        assert response1.json().get("name") == "Home"
        assert response2.status_code == 200
        assert response2.json().get("id") == 3
        assert response2.json().get("name") == "Home2"

    @pytest.mark.django_db
    def test_category_detail(self, api_client: APIClient):
        url1 = 'http://127.0.0.1:8000/api/v1/category/1/'
        url2 = 'http://127.0.0.1:8000/api/v1/category/2/'
        response1 = api_client.get(url1)
        response2 = api_client.get(url2)
        assert response1.status_code == 404
        assert response1.json().get("detail") == "No Category matches the given query."
        assert response2.status_code == 200
        assert "id" in response2.json().keys()
        assert "name" in response2.json().keys()
        assert response2.json().get("id") == 2




