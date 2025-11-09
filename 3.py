def fractional_kanpsack(value,weight,capacity):
    n=len(value)
    ratio=[]
    for i in range(n):
        ratio.append((value[i]/weight[i],value[i],weight[i]))

    ratio.sort(reverse=True)
    total_value=0.0

    for r,v,w in ratio:
        if capacity >=w:
            capacity-=w
            total_value +=v

        else:
            total_value += r*capacity
            break
    return total_value

value=[60,100,120]
weight=[10,20,30]
capacity=50

fr_knapsack=fractional_kanpsack(value,weight,capacity)

print("max value :",fr_knapsack)