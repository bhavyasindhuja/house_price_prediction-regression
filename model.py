import pandas as pd              #import necessary libraries
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_absolute_error

df=pd.read_csv("dataset.csv")  

df.isna().sum()

X = df.drop(["Id", "SalePrice"], axis=1)
y = df["SalePrice"]

mn=MinMaxScaler()   # data normalization
norm=mn.fit_transform(X)

x_train,x_test,y_train,y_test=train_test_split(norm,y,test_size=0.3) 

le=LinearRegression()       #model training
x1=le.fit(x_train,y_train)

import pickle

pickle.dump(x1, open("model.pkl", "wb"))