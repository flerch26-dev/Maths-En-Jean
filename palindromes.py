import matplotlib.pyplot as plt

results = []

def steps():
    global number
    for i in range(10000):
        reverse = int(number[::-1])
        s = str(int(number) + reverse)
        if int(number) == int(reverse):
            results.append(i)
            return
        number = s
    results.append(i)
    #print(len(results))

number = 689
steps()
print()
#for i in range(1000):
#   number = str(i)
#    steps()

plt.plot(results, ".")
plt.show()

#print(results)

#print(results, len(results))
for i in range (1000):
    if results.count(i) != 0:
        #print(i)
        pass
