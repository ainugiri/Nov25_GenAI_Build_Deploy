# sqft        price
# 600         6000000, 5980000, 6010000, 6020000, 5980000, 
# 800         8000000, 7995000, 7985000, 7900000, 
# 1000        10000000
# 1200        12000000
# 1600        800000, 15900000,16000000,161000000,
# 1900        19000000

import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score


area = np.array([
    600,600,600,600,600,600,
    800,800,800,800,800,800,
    1000,1000,1000,1000,1000,1000,
    1200,1200,1200,1200,
    1500,1500,1500,1500,1500,1500,
])

price = np.array([
    60,60,60,60,60,60,
    80, 80,80,80,80,80,
    100,100,100,100,100,100,
    120,120,120,120,
    150,150,150,150,150,150])
plt.scatter(area, price)
plt.show()

model = LinearRegression()
model.fit(area.reshape(-1, 1), price)
pre_price = model.predict(area.reshape(-1,1))
print("Coeff ", model.coef_)
print("Intercept : ",model.intercept_)
plt.scatter(area, pre_price)
plt.plot(area,pre_price)
plt.show()

print(f"Area {area}, Price : {pre_price}")
print("R2 Score", r2_score(price, pre_price))

area2 = int(input("Enter the area in sqft :"))
pre_price = model.predict(np.array([[area2]]))
print(f"The predicted price for the {area2} sqft is {pre_price}")