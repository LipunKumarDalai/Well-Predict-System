import pymongo
import certifi
import pandas as pd
import json
from src.logger import logging
from src.exception import custom_exception
from src.constants import MONGODB_URL_KEY, DATABASE_NAME, COLLECTION_NAME
import sys
import os
ce = certifi.where()
class mongo_db_connection:
    client = None
    def __init__(self,database_name: str=DATABASE_NAME):
        try:
            if mongo_db_connection.client is None:
                mongo_db_url = os.getenv(MONGODB_URL_KEY)
                if mongo_db_url is None:
                    raise custom_exception(error_message="Mongodb url not found", error_detail=sys)
                mongo_db_connection.client = pymongo.MongoClient(mongo_db_url,tlsCAFile=ce)
            self.db = mongo_db_connection.client[database_name]
            self.collection = self.db[COLLECTION_NAME]
        except Exception as e:
            raise custom_exception(error_message="Error while connecting to mongodb", error_detail=e)