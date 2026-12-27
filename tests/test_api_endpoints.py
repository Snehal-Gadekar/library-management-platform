def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "UP"


def test_register_user_endpoint(client):
    response = client.post("/api/users", json={
        "user_id": "U301",
        "name": "API Test Student",
        "email": "apitest@example.com",
        "role": "Student"
    })

    assert response.status_code == 201


def test_get_user_endpoint(client):
    response = client.get("/api/users/U101")

    assert response.status_code == 200


def test_user_not_found_endpoint(client):
    response = client.get("/api/users/U999")

    assert response.status_code == 404


def test_get_books_endpoint(client):
    response = client.get("/api/books")

    assert response.status_code == 200
    assert "books" in response.get_json()


def test_add_book_endpoint(client):
    response = client.post("/api/books", json={
        "book_id": "B301",
        "title": "DevOps Fundamentals",
        "author": "Test Author",
        "isbn": "9781234567897",
        "total_copies": 5
    })

    assert response.status_code == 201


def test_borrow_book_endpoint(client):
    response = client.post("/api/borrow", json={
        "user_id": "U101",
        "book_id": "B001"
    })

    assert response.status_code == 200


def test_return_book_endpoint(client):
    borrow_response = client.post("/api/borrow", json={
        "user_id": "U101",
        "book_id": "B001"
    })

    assert borrow_response.status_code == 200

    response = client.post("/api/return", json={
        "user_id": "U101",
        "book_id": "B001"
    })

    assert response.status_code == 200


def test_dashboard_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
