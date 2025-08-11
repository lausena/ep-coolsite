import pytest
from src.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Test home page loads successfully"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome to My Personal Site' in response.data

def test_work_page(client):
    """Test work page loads successfully"""
    response = client.get('/work')
    assert response.status_code == 200
    assert b'Professional Work' in response.data

def test_contact_page(client):
    """Test contact page loads successfully"""
    response = client.get('/contact')
    assert response.status_code == 200
    assert b'Get In Touch' in response.data

def test_navigation_links(client):
    """Test navigation links are present on all pages"""
    pages = ['/', '/work', '/contact']
    
    for page in pages:
        response = client.get(page)
        assert response.status_code == 200
        assert b'Gabriel Sena' in response.data  # Nav logo
        assert b'Home' in response.data
        assert b'Work' in response.data
        assert b'Contact' in response.data

def test_404_page(client):
    """Test 404 page for non-existent routes"""
    response = client.get('/nonexistent')
    assert response.status_code == 404