from setUp import machines, waferCount, flow
import numpy as np

queues = []
for i in range(14):
   queues.append([])

machines = []
for i in range(8):
    machines.append(np.full((machines[i]["quantity"], machines[i]["capacity"])))

def importSample(FN):
 with open(FN, "r") as F:
    wafers = []
    for i in range(waferCount):
       line = F.readline().split()
       wafers.append({"id" : line[0], "layeCount" : line[1], "startList": []})
    return wafers

def main():
    fileName = "sample1.txt"
    wafers = importSample(fileName)

    Dwafers = []
    for i in range(waferCount):
       Dwafers.append([])

    time = 0

    while(1):
        machines[0][0, :] -= 0.5
    

if __name__ == "__main__":
    main()