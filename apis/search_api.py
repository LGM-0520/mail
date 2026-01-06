import requests

import config
from utils.str_dict import StrDict


class SearchAPI:
    @classmethod
    def search(cls,authorization,data):
        token = {"authorization":authorization}
        data=StrDict.str_to_dict(data)
        res = requests.get(config.project_url +"/product/list", json=data, headers=token)
        return res


