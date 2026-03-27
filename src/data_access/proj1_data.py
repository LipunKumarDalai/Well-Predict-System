import sys
import os
import pandas as pd
from src.configuration.mongo_db_connection import mongo_db_connection
from src.exception import custom_exception
from constants import DATABASE_NAME, COLLECTION_NAME
from typing import Optional
class Well_data:
    def __init_(self):
        try:
            self.client = mongo_db_connection(database_name=DATABASE_NAME)
        except Exception as e:
            raise custom_exception(e,sys)
    
    def get_data(self, database_name: Optional[str]=None, collection_name: str=COLLECTION_NAME):
        try:
            if self.database_name is None:
                collection = self.client.database[collection_name]
            else:
                collection = self.client.database[database_name][collection_name]
            
            df = pd.DataFrame(list(collection.find()))
            if "id" in df.columns:
                df.drop(columns=["id"],inplace=True)
                print("droped id column")
            print("Data fetched successfully")
            return df
        except Exception as e:
            raise custom_exception(e,sys)
             