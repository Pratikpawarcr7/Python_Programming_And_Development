import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error,r2_score


def MarvellousRegression(DataPath):
    border = "-"*40

# Step 1 : Load the data

    print(border)
    print("Step 1: Load the Data")
    print(border)

    df = pd.read_csv(DataPath)

    print(df.head())

    print(border)
    print("Step 2 : Remove Unwanted Columns")
    print(border)

    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"]) 

    print(df.head())

     # Step 3 : Check missing values

    print(border)
    print("Step 3 : Check missing values") 
    print(border)


    print(border)
    print(df.isnull().sum())
    print(border)

    # Step 4 : Statistical Summary

    print(border)
    print("Step 4 : Statistical Summary")
    print(border)

    print(df.describe())


    # Step 5 : Correlation

    print(border)
    print("Step 5 : Correlation")
    print(border)

    print(df.corr())

    
    # Step 6 : Separate independent and dependent variables

    print(border)
    print("Step 6 : Separate independent and dependent variables")
    print(border)

    X = df[["TV","radio","newspaper"]]

    Y = df["sales"]

    print("Independent Variable : ")
    print(X.head())

    print("Dependent Variable : ")
    print(Y.head())

    # Step 7 : Split the dataset

    print(border)
    print("Step 7 : Split the datase")
    print(border)

    X_train,X_test,Y_train,Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
        
    )

    print("Training Data : ",X_train.shape)
    print("Testing Data : ",X_test.shape)

   # Step 8 : Create & train the model

    print(border)
    print("Step 8 : Create & train the model")
    print(border)

    model = LinearRegression()

    model = model.fit(X_train,Y_train)

    print("Model Train Sucessfully : ")

     # Step 9 : Test the model

    print(border)
    print("Step 9 : Test the model")
    print(border)

    Y_pred = model.predict(X_test)

    print("Expected Answer : ")
    print(Y_test[:3])

    print("Predicted Answer : ")
    print(Y_pred[:3])

     # Step 10 : Evaluate the model
     
    print(border)
    print("Step 10 : Evaluate the model")
    print(border)

    MSE = mean_squared_error(Y_test,Y_pred)

    RMSE = np.sqrt(MSE)

    R2 = r2_score(Y_test,Y_pred)

    print("MSE : ",MSE)
    print("RMSE : ",RMSE)
    print("R2 : ",R2)

     # Step 11 : Display Coefficient

    print(border)
    print("Step 11 : Display Coefficient") 
    print(border)

    print("TV coefficient : ",model.coef_[0])
    print("Radio coefficient : ",model.coef_[1])
    print("Newspaper coefficient : ",model.coef_[2])

    print("Intercept : ",model.intercept_)
  


def main():
    MarvellousRegression("Advertising.csv")

if __name__ == "__main__":
    main()