import os

import openpyxl

from config import datas_path

class ReadExcel:
    @classmethod
    def read_excel(cls,file_path, sheet_name):
        datas=[]
        try:
            wb =openpyxl.load_workbook(file_path)
            sheet =wb[sheet_name]
            for row in sheet.iter_rows(min_row=2):
                data=tuple([i.value for i in row])
                datas.append(data)
        except Exception as e:
            print("读取excel文件失败，原因是{}".format(e))
        print(datas)
        return datas