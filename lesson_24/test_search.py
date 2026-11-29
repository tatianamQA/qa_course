import logging
import pytest
import requests
from requests.auth import HTTPBasicAuth
from cars_data import cars_db


logger = logging.getLogger("cars_search")
logger.setLevel(logging.INFO)
console_handler = logging.StreamHandler()
file_handler = logging.FileHandler("test_search.log", encoding="utf-8")
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)
logger.addHandler(console_handler)
logger.addHandler(file_handler)


BASE_URL = "http://127.0.0.1:8080"

@pytest.fixture(scope="class")
def auth_session():
    session = requests.Session()
    response = session.post(f"{BASE_URL}/auth", auth=HTTPBasicAuth("test_user", "test_pass"))
    assert response.status_code == 200
    token = response.json()["access_token"]
    session.headers.update({"Authorization": "Bearer " + token})
    logger.info("Авторизація успішна")
    yield session
    session.close()

class TestCarsSearch:
    def test_auth(self, auth_session):
        logger.info("Отримали сесію")

    @pytest.mark.parametrize("sort_by, limit", [
        ("price", 5),
        ("year", 3),
        ("engine_volume", 6),
        ("brand", 4),
        ("price", 1),
        ("year", 30),
    ])
    def test_search(self, auth_session, sort_by, limit):
        response = auth_session.get(f"{BASE_URL}/cars", params={"sort_by": sort_by, "limit": limit})
        cars = response.json()
        logger.info(f"sort_by {sort_by}, limit {limit}, total {len(cars)}")
        assert response.status_code == 200
        assert len(cars) == min(limit, len(cars_db))
        expected = sorted(cars, key=lambda car: car[sort_by])
        assert cars == expected

