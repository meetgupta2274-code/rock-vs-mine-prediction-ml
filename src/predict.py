import numpy as np
import pickle

# load trained model
model = pickle.load(open("models/sonar_model.pkl", "rb"))

# example sonar input
input_data = (
0.0134,0.0172,0.0178,0.0363,0.0444,0.0744,0.0800,0.0456,0.0368,0.1250,0.2405,0.2325,0.2523,0.1472,0.0669,0.1100,0.2353,0.3282,0.4416,0.5167,0.6508,0.7793,0.7978,0.7786,0.8587,0.9321,0.9454,0.8645,0.7220,0.4850,0.1357,0.2951,0.4715,0.6036,0.8083,0.9870,0.8800,0.6411,0.4276,0.2702,0.2642,0.3342,0.4335,0.4542,0.3960,0.2525,0.1084,0.0372,0.0286,0.0099,0.0046,0.0094,0.0048,0.0047,0.0016,0.0008,0.0042,0.0024,0.0027,0.0041
)

# convert to numpy array
input_data = np.asarray(input_data)

# reshape for prediction
input_data = input_data.reshape(1,-1)

prediction = model.predict(input_data)

if prediction[0] == "R":
    print("Prediction: Rock")
else:
    print("Prediction: Mine")