from sklearn.linear_model import LinearRegression
import pandas as pd
import pickle

df = pd.read_csv("house_price_dataset_clean.csv")

X = df[["Size (sq. ft.)","Bedrooms","Bathrooms","Age of House (Years)","Distance to City Center (Miles)"]]
y= df["Price"]

model =LinearRegression()
model.fit(X,y)

#pred_price = model.predict([[1200,3,3,2,4]])
#print(pred_price)

fh= open("trained_model.pkl","wb")
pickle.dump(model, fh)
fh.close()