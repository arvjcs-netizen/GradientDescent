def func(k,w,b, x):
    return k*(x**2) + w*x + b
def costFunc(data, func, k, w, b):
    cost = 0
    error = 0 
    for pair in data:
        error = pair[1] - func(k, w, b, pair[0])
        cost += error**2
    cost = cost/len(data)
    cost = cost/2
    return cost
def derK(data, func, k, w, b):
    gradient = 0
    error = 0 
    for pair in data:
        error = func(k, w, b, pair[0]) - pair[1]
        gradient += error*(pair[0]**2)
    gradient = gradient/len(data)
    return gradient
def derW(data, func, k, w, b):
    gradient = 0
    error = 0 
    for pair in data:
        error = func(k, w, b, pair[0]) - pair[1]
        gradient += error*pair[0]
    gradient = gradient/len(data)
    return gradient
def derB(data, func, k, w, b):
    gradient = 0
    error = 0 
    for pair in data:
        error =  func(k, w, b, pair[0]) - pair[1] 
        gradient += error
    gradient = gradient/len(data)
    return gradient
def linearRegression(data, func, derK, derW, derB, costFunc,k, w, b, alpha, loops):
    costHistory = []
    outK = k
    outW = w
    outB = b
    for i in range(loops):
        costHistory.append(costFunc(data, func, outK, outW, outB))
        dK = derK(data, func, outK, outW, outB)
        dW = derW(data, func, outK, outW, outB)
        dB = derB(data, func, outK, outW, outB)
        tempK = outK - alpha*dK
        tempW = outW - alpha*dW
        tempB = outB - alpha*dB
        outK = tempK
        outW = tempW
        outB = tempB
    return [outK, outW, outB, costHistory]
data = [(1,2), (2,3), (3,4), (4,5), (5,6)]
k = 0
w = 0 
b = 0 
alpha = 0.001
loops = 100000
prediction = linearRegression(data, func, derK, derW, derB, costFunc,k, w, b, alpha, loops)
k = prediction[0]
w = prediction[1]
b = prediction[2]
costHistory = prediction[3]
def predictionFunc(x):
    return k*(x**2) + w * x + b
print(costHistory)
print(k, w, b)
