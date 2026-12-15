import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,r2_score

def  Laptop_Regression(DataPath):

    border = "="*70

    print(border)
    print("Step 1 : Load the DataSet ")
    print(border)
    
    df = pd.read_csv(DataPath)

    print("DataSet Loade Successfully : ")

    print("Initially Records :")
    print(df.head())    

def main():

    Laptop_Regression("laptops.csv")

if __name__ == "__main__":
    main()