import os
from dataclasses import dataclass
from datetime import datetime
from constants import *
timestamp = datetime.now().strftime("%m_%d_%Y_%H_%M_%S")

@dataclass
class TrainingPipelineConfig:
    artifact_dir: str = os.path.join(ARTIFACT_DIR,timestamp)
    timestamp: str = timestamp

train_pipepline_config: TrainingPipelineConfig = TrainingPipelineConfig()

@dataclass
class data_ingestion_config:
    data_ingestion_dir: str = os.path.join(train_pipepline_config.artifact_dir,DATA_INGESTION_DIR_NAME)
    feature_store_dir: str = os.path.join(data_ingestion_dir,DATA_INGESTION_FEATURE_STORE_DIR)
    ingested_dir: str = os.path.join(data_ingestion_dir,DATA_INGESTION_INGESTED_DIR)
    train_file_path: str = os.path.join(ingested_dir,DATA_INGESTION_TRAIN_FILE_NAME)
    test_file_path: str = os.path.join(ingested_dir,DATA_INGESTION_TEST_FILE_NAME)
    train_test_split_ratio: float = DATA_INGESTION_TRAIN_TEST_SPLIT_RATIO
