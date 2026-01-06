import pytest

from apis.Login_api import Login_api
from utils.log_util import LogUtil


@pytest.fixture(scope="function")
def login():
    login_data = {"username": "admin", "password": "macro123"}
    res = Login_api.login(login_data)
    token = res.json()["data"]["token"]
    tokenHead = res.json()["data"]["tokenHead"]
    authorization=tokenHead+token
    yield authorization
@pytest.fixture(scope="class")
def get_logger():
    logger =LogUtil.get_logger()
    yield logger

