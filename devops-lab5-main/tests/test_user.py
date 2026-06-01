 from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Существующие пользователи[cite: 2]
users = [
    {
        'id': 1,
        'name': 'Ivan Ivanov',
        'email': 'i.i.ivanov@mail.com',
    },
    {
        'id': 2,
        'name': 'Petr Petrov',
        'email': 'p.p.petrov@mail.com',
    }
][cite: 2]

def test_get_existed_user():
    '''Получение существующего пользователя'''[cite: 2]
    response = client.get("/api/v1/user", params={'email': users[0]['email']})[cite: 2]
    assert response.status_code == 200[cite: 2]
    assert response.json() == users[0][cite: 2]

def test_get_unexisted_user():
    '''Получение несуществующего пользователя'''[cite: 2]
    response = client.get("/api/v1/user", params={'email': 'unknown@mail.com'})
    assert response.status_code == 404

def test_create_user_with_valid_email():
    '''Создание пользователя с уникальной почтой'''[cite: 2]
    new_user = {
        'id': 3,
        'name': 'Alex Smirnov',
        'email': 'a.smirnov@mail.com'
    }
    response = client.post("/api/v1/user", json=new_user)
    assert response.status_code == 200 or response.status_code == 201

def test_create_user_with_invalid_email():
    '''Создание пользователя с почтой, которую использует другой пользователь'''[cite: 2]
    invalid_user = {
        'id': 4,
        'name': 'Duplicate User',
        'email': users[0]['email'] # Дубликат email
    }
    response = client.post("/api/v1/user", json=invalid_user)
    assert response.status_code == 400

def test_delete_user():
    '''Удаление пользователя'''[cite: 2]
    response = client.delete("/api/v1/user", params={'email': users[1]['email']})
    assert response.status_code == 200
