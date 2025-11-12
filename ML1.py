# set of technologiest -> learn from data. understand the pattern 
#  make the decision
from sklearn.linear_model import LinearRegression
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
Exp = np.array([0,0,0,0,0,0,
            1,1,1,1,1,1,
            2,2,2,2,2,2,
            3,3,3,3,3,3,
            4,4,4,4,4,4,
            5,5,5,5,5,5,
            6,6,6,6,6,6]).reshape(-1,1)
Sal = np.array([2,2,2,2,2,2,
            3,3,3,3,3,3,
            4,4,4,4,4,4,
            # 5,4.5,5.5,5.6,5.1,5.2,
            5,5,5,5,5,5,
            6,6,6,6,6,6,
            7,7,7,7,7,7,
            8,8,8,8,8,8]).reshape(-1,1)
model = LinearRegression()
model.fit(Exp,Sal)
Predicted_Sal1 = model.predict(Exp)

plt.scatter(Exp,Sal,marker='x',color="red")
plt.plot(Exp,Predicted_Sal1)
plt.show()
ui_exp = int(input("Exp : "))
predicted_sal = model.predict([[ui_exp]])
print(predicted_sal)
plt.scatter(Exp,Sal,marker='x',color="red")
plt.scatter(ui_exp, predicted_sal, marker='o',color='blue')
plt.plot(Exp,Predicted_Sal1)
plt.show()

print(f"Intercept : {model.intercept_}")
print(f"Coefficient : {model.coef_[0]}")