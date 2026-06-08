def func(w,b, x):
    return w*x + b
def costFunc(data, func, w, b):
    cost = 0
    error = 0 
    for pair in data:
        error = pair[1] - func(w, b, pair[0])
        cost += error**2
    cost = cost/len(data)
    cost = cost/2
    return cost
def derW(data, func, w, b):
    gradient = 0
    error = 0 
    for pair in data:
        error = func(w, b, pair[0]) - pair[1]
        gradient += error*pair[0]
    gradient = gradient/len(data)
    return gradient
def derB(data, func, w, b):
    gradient = 0
    error = 0 
    for pair in data:
        error =  func(w, b, pair[0]) - pair[1] 
        gradient += error
    gradient = gradient/len(data)
    return gradient
def linearRegression(data, func, derW, derB, costFunc, w, b, alpha, loops):
    costHistory = []
    outW = w
    outB = b
    for i in range(loops):
        costHistory.append(costFunc(data, func, outW, outB))
        dW = derW(data, func, outW, outB)
        dB = derB(data, func, outW, outB)
        tempW = outW - alpha*dW
        tempB = outB - alpha*dB
        outW = tempW
        outB = tempB
    return [outW, outB, costHistory]
data = [(1,2), (2,3), (3,4), (4,5), (5,6)]
w = 0 
b = 0 
alpha = 0.01
loops = 10000
prediction = linearRegression(data, func, derW, derB, costFunc, w, b, alpha, loops)
w = prediction[0]
b = prediction[1]
costHistory = prediction[2]
def predictionFunc(x):
    return w * x + b
print(costHistory)
print(w, b)
