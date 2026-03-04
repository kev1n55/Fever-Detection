import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
#temperature of the subject for 2 weeks
temps=np.random.normal(36.8, 0.15, 100)
#reshaping temp to a column vector to fit the model
X=np.array(temps).reshape(-1,1)

#training the Isolation Forest model
model=IsolationForest(contamination=0.1)#10% anomalies
model.fit(X)
print("Temperature model trained successfully\n")

#plotting the temp data
plt.scatter(range(len(temps)), temps)
plt.title("Weekly Temperature Data")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.show()

#Prediction of fever
while True:
    temp=float(input("The current temperature:"))
    prediction=model.predict([[temp]])#model need 2d array
    if temp<np.mean(temps):
        print("Body temperature is below normal range")
    if prediction==-1: #anomaly detected
        print("Fever detected!")
    else:
        print("Temperature normal")

