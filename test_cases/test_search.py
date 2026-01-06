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

datas=ReadExcel.read_excel(file_path=os.path.join(config.datas_path,"maildatas.xlsx"),sheet_name="search")
@allure.feature("搜索模块")
@allure.story("搜索接口")
class Testsearch:
    @pytest.mark.parametrize("title,data,code,msg,statuscode", datas)
    @allure.title("{title}")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search(self,title,data,code,msg,statuscode,login):
        with allure.step("搜索"):
            res=SearchAPI.search(login,data)
            print(res.json())
            AssertUtil.assert_info(res,status_code=statuscode,code=code,msg=msg)