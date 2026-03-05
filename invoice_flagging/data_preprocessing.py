import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib
import os

def load_invoce_data():
    conn = sqlite3.connect("/Users/abhis/Desktop/DataAnalysis_Projects/ML_Vendor_Invoice_Intelligence_System/data/inventory.db")

    query = """
        WITH purchase_agg AS (
                                SELECT 
                                        p.PONumber,
                                        COUNT(distinct p.Brand) as total_brands,
                                        SUM(p.Quantity) as total_item_quantity,
                                        SUM(p.Dollars) as total_item_dollars,
                                        ROUND(avg(julianday(p.ReceivingDate) - julianday(p.PODate)),2) as avg_receiving_delay
                            
                                FROM    purchases p
                                GROUP BY p.PONumber

                            )
                            SELECT
                                    vi.Quantity as invoice_quantity,
                                    vi.Dollars as invoice_dollars,
                                    vi.Freight,
                                    ROUND(julianday(vi.PayDate) - julianday(vi.PODate),2) as days_po_to_invoice,
                                    ROUND(julianday(vi.PayDate)- julianday(vi.InvoiceDate),2) as days_to_pay,
                                    pa.total_brands,
                                    pa.total_item_quantity,
                                    pa.total_item_dollars,
                                    pa.avg_receiving_delay
                            FROM   vendor_invoice vi   
                            LEFT JOIN purchase_agg pa 
                                    ON vi.PONumber = pa.PONumber
            """

    df = pd.read_sql_query(query,conn)
    conn.close()
    return df



def creat_invoice_risk_label(row):
    if abs(row['invoice_dollars'] - row['total_item_dollars']) > 5:
        return 1
    if row['avg_receiving_delay'] > 10:
            return 1
    return 0 

def apply_labels(df):
    df["flag_invoice"] = df.apply(creat_invoice_risk_label, axis=1)
    return df

def split_data(df, features, target):
     X = df[features]
     y = df[target]

     return train_test_split(
          X, y, test_size= 0.2, random_state = 42
     )

def scale_features(X_train, X_test, scaler_path):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Ensuer directory exists
    directory = os.path.dirname(scaler_path)
    if directory:
        os.makedirs(directory, exist_ok = True)
    joblib.dump(scaler, scaler_path)
    return X_train_scaled, X_test_scaled