import requests

import config


class Login_api:
    @classmethod
    def login(cls,data):
        url=config.project_url+"/admin/login"
        res=requests.post(url,json=data)
        return res


