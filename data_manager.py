import os
import glob
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from kaggle.api.kaggle_api_extended import KaggleApi

class DataManager:
    def __init__(self):
        self.api = KaggleApi()
        self.api.authenticate()

    def search_kaggle(self, query):
        """Kaggle se datasets search karta hai."""
        try:
            datasets = self.api.dataset_list(search=query, max_size=50000000)
            # Use ref in title to ensure unique dictionary keys
            return {f"{d.title} ({d.ref})": d.ref for d in datasets[:15]}
        except Exception as e:
            raise Exception(f"Search failed: {e}")

    def download_dataset(self, dataset_ref):
        """Purani files delete karke naya data download karta hai."""
        # Cleanup old CSVs
        for f in glob.glob("*.csv"):
            try: os.remove(f)
            except: pass
        
        self.api.dataset_download_files(dataset_ref, path=".", unzip=True)
        csv_files = glob.glob("*.csv")
        if csv_files:
            latest_file = max(csv_files, key=os.path.getctime)
            return pd.read_csv(latest_file)
        return None

    def clean_data(self, df):
        """Numeric aur Categorical data ko clean karta hai."""
        num_cols = df.select_dtypes(include=np.number).columns
        cat_cols = df.select_dtypes(include='object').columns
        
        if len(num_cols) > 0:
            df[num_cols] = SimpleImputer(strategy='mean').fit_transform(df[num_cols])
        if len(cat_cols) > 0:
            df[cat_cols] = SimpleImputer(strategy='most_frequent').fit_transform(df[cat_cols])
            df[cat_cols] = df[cat_cols].astype(str)
        return df
