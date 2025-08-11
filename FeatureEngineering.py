from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd
import numpy as np

class TelcoFeatureEngineer(BaseEstimator, TransformerMixin):
    def __init__(self, service_cols=None):
        self.service_cols = service_cols or ['PhoneService','MultipleLines','OnlineSecurity','OnlineBackup','DeviceProtection','TechSupport','StreamingTV','StreamingMovies']
    def fit(self, df, y=None):
        return self
    def transform(self, df):
        df = df.copy()
        df['num_services'] = df[self.service_cols].apply(lambda row: sum(row == 'Yes'), axis=1)
        df['tenure_group'] = pd.cut(df['tenure'], bins=[-1,6,12,24,48,72],labels=['<6','6-12','12-24','24-48','48+'])
        df['is_auto_payment'] = df['PaymentMethod'].str.contains('automatic', case=False, na=False).astype(int)
        df['MonthlyChargeRatio'] = np.where(df['tenure'] != 0,df['TotalCharges'] / df['tenure'],0 )
        df['LongTermCustomer'] = (df['tenure'] > 24).astype(int)
        
        return df
