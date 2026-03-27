import pandas as pd
import os
import sys
from src.exception import custom_exception
from src.data_access.proj1_data import Well_data
from src.entity.artifact_entity import DataIngestionArtifact
from src.entity.config_entity import data_ingestion_config
from src.logger import logging
from src.constants import *
from sklearn.model_selection import train_test_split

class DataIngestion:
    def __init__(self):
        self.data = Well_data()
        self.data_ingestion_config = data_ingestion_config()

    def load_df_from_mongo(self)-> pd.DataFrame:
        try:
            logging.info("Data loading from mongodb started")
            df = self.data.get_data()
            logging.info("Data loading from mongodb completed")
            return df
        except Exception as e:
            raise custom_exception(e,sys)
        
    def train_test_split(self,df: pd.DataFrame)-> tuple:
        try:
            logging.info("Train test split started")
            train,test = train_test_split(df,test_size=self.data_ingestion_config.train_test_split_ratio,random_state=12)
            logging.info("Train test split completed")
            return train,test
        except Exception as e:
            raise custom_exception(e,sys)
    def initiate_data_ingestion(self)->DataIngestionArtifact:
        try:
            df =  self.load_df_from_mongo()
            train, test = self.train_test_split(df)
            df.to_csv(self.data_ingestion_config.feature_store_dir, index=False)
            train.to_csv(self.data_ingestion_config.train_file_path, index=False)
            test.to_csv(self.data_ingestion_config.test_file_path, index=False)

            data_ingestion_artifact = DataIngestionArtifact(train_file_path=self.data_ingestion_config.train_file_path,
            test_file_path=self.data_ingestion_config.test_file_path,
            )
            logging.info("Data ingestion completed")
            return data_ingestion_artifact
        except Exception as e:
            raise custom_exception(e,sys)



        


