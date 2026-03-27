import os
import sys
from src.logger import logging
import exception

def error_message_detail(error, error_detail:sys):
    _,_,exc_tb = error_detail.exc_info() #get traceback details
    file_name = exc_tb.tb_frame.f_code.co_filename #get file name
    line_no = exc_tb.tb_lineno #get line number
    error_message = "Error occured in python script name [{file_name}] line number [{line_no}] error message [{error_msg}]".format(
        file_name=file_name,
        line_no=line_no,
        error_msg=error
    )
    logging.error(error_message)
    return error_message

class custom_exception(Exception):
    def __init__(self, error_message:str, error_detail:sys):
        super().__init__(error_message) #call parent class constructor 
        self.error_message = error_message_detail(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message

        
    