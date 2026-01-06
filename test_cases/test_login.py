import os

import allure
import pytest
import requests

import config
from apis.Login_api import Login_api
from apis.search_api import SearchAPI
from utils.assert_util import AssertUtil
from utils.read_excel import ReadExcel
from utils.str_dict import StrDict

datas=ReadExcel.read_excel(file_path=os.path.join(config.datas_path,"maildatas.xlsx"),sheet_name="login")
@allure.feature("登录模块")
@allure.story("登录接口")
class TestLogin:
    @pytest.mark.parametrize("title,data,code,msg,statuscode", datas)
    @allure.title("{title}")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login(self,title,data,code,msg,statuscode,login):
        with allure.step("登录"):
            data=StrDict.str_to_dict(data)
            res=Login_api.login(data)
            print(res.json())
        AssertUtil.assert_info(res, status_code=statuscode, code=code, msg=msg)