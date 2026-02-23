import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
def derivativeSigmoid(x):
    return x * (1 - x)

#learing rate
learningRate=0.1

# input array is generally represeted as [N,F] and more framework compatiblity
# N is number of samples and F is number of features
input=np.array([[0,0],[0,1],[1,0],[1,1]])
exceptOutput=np.array([[1],[0],[0],[1]])

#layers=[input_layer, hidden_layer(s), output_layer]
layers=[2,2,1]

#initialize random weight and bias for each layer
weight=[]
bias=[] 

#input matrix*weight matrix is to be done so we need to initialize weight matrix dimension accordingly
#bias matrix is added only after matrix multiplication so we need to initialize bias matrix dimension [1*number of neurons in the next layer] 
for i in range(len(layers)-1):
    weight.append(np.random.uniform(-1,1,(layers[i], layers[i+1])))
    bias.append(np.random.uniform(-1,1,(1, layers[i+1])))

for _ in range(100000):
    #forward propogation
    #calculate activations
    activations=[input]
    for i in range(len(layers)-1):
        activations.append(sigmoid(np.dot(activations[-1],weight[i])+bias[i]))

    error=exceptOutput - activations[-1]
      # Backpropagation
    deltas = []
    # Output layer 
    deltas.append(error * derivativeSigmoid(activations[-1]))

    # Hidden layer deltas (reverse order)
    for i in range(len(layers)-2, 0, -1):
        deltas.append(np.dot(deltas[-1], weight[i].T) * derivativeSigmoid(activations[i]))

    # Reverse 
    deltas.reverse()

    # Compute gradients
    for i in range(len(weight)):
        weightGradient = np.dot(activations[i].transpose(), deltas[i])
        biasGradient = np.sum(deltas[i], axis=0, keepdims=True)

        # Update weights
        weight[i] += learningRate * weightGradient
        bias[i] += learningRate * biasGradient
print("after backpropagation Result:\n", activations[-1].round(decimals=0).astype(int))
