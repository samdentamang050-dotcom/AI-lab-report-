import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
def derivativeSigmoid(x):
    return x * (1 - x)

#learing rate
learningRate=0.1
input=np.array([[0,0],[0,1],[1,0],[1,1]])
exceptOutput=np.array([[0],[0],[0],[1]])


weight=np.random.uniform(0,1,(2, 1))
bias=np.random.uniform(0,1)


hiddenLayer=np.dot(input, weight) + bias
outputLayer=np.round(sigmoid(hiddenLayer), decimals=0)

print("Result:\n", outputLayer)
print("Accuracy:\t", np.mean(outputLayer == exceptOutput)*100, "%")

#Perceptron Learning Algorithm
for _ in range(1000):
    for i in range(len(input)):
        error=exceptOutput[i] - outputLayer[i]
        for j in range(len(input[i])):
            weight[j] += learningRate * error * input[i][j]
        bias += learningRate * error
        hiddenLayer=np.dot(input, weight) + bias
        outputLayer=np.round(sigmoid(hiddenLayer), decimals=0)

print("after perceptron Result:\n", outputLayer)
print("Accuracy:\t", np.mean(outputLayer == exceptOutput)*100, "%")