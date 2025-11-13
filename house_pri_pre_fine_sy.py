import pandas as pd
data ={
    "size" : [6,6,6,6,6,6,
              7,7,7,7,7,7,
              8,8,8,8,8,8,
              9,9,9,9,9,9,
              10,10,10,10,10,10],
    "br" : [1,2,1,2,1,2,
            1,2,1,2,1,2,
            1,2,1,2,1,2,
            1,2,3,1,2,3,
            1,2,3,1,2,3],
    "age" :[0,0,5,5,10,10,
            0,0,5,5,10,10,
            0,0,5,5,10,10,
            0,0,0,5,5,500,
            5,5,5,10,10,10],
    "price" : [70,80,65,75,60,70,
               80,90,75,85,None,80,
               90,1000,85,95,80,90,
               100,110,115,95,105,110,
               110,120,125,105,115,120]        
}

df = pd.DataFrame(data)
print(df)


df = df.dropna()
print(df)

q1 = df["age"].quantile(0.25)
q2 = df["age"].quantile(0.75)
IQR = q2 - q1
print(f"q1 = {q1}, q2 = {q2}, IQR = {IQR}")

df_clean = df[(df["age"] >= q1 - 1.5 * IQR) & (df["age"] <= q2 + 1.5 * IQR)]
print(df_clean) 


q1 = df["price"].quantile(0.25)
q2 = df["price"].quantile(0.75)
IQR = q2 - q1
print(f"q1 = {q1}, q2 = {q2}, IQR = {IQR}")

df_clean = df[(df["price"] >= q1 - 1.5 * IQR) & (df["price"] <= q2 + 1.5 * IQR)]
print(df_clean) 