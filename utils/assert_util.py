class AssertUtil:
    @staticmethod
    def assert_info(res,status_code=None,code=None,msg=None):
        if status_code:
            assert res.status_code == status_code
        if code:
            assert res.json()['code'] == code
        if msg:
            assert msg in res.json().get('message')