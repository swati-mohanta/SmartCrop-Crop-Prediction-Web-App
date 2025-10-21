import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv('Crop_recommendation.csv')

data.head()

data.shape

data.isnull().sum()

# Split features and labels
X = data.iloc[:,:-1] #features
y = data.iloc[:,-1] #labels

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

X_train.head()
y_train.head()

# Create the model
model = RandomForestClassifier()

model.fit(X_train,y_train)

# Make Predictions on test data
# predictions = model.predict(X_test)

pickle.dump(model, open("model.pkl", "wb"))
# Evaluate the model
# accuracy = model.score(X_test,y_test)
# print("Accuracy: ",accuracy)

# Example Usage: Predict crop for a new set of features
# new_features = [[36, 58, 25, 28.66024, 59.31981, 8.399136, 36.9263]]
# prediction_crop = model.predict(new_features)
# print("Predicted crop: ",prediction_crop)