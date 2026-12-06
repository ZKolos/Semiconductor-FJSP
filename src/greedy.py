from setUp import machines, waferCount, flow

T=100000


def importSample(FN):
 with open(FN, "r") as F:
    wafers = []
    for i in range(waferCount):
       line = F.readline().split()
       wafers.append({"id" : line[0], "layerCount" : line[1], "startList": []})
    return wafers

def generateDecisionMatrix(waferCount=waferCount, machines=machines, T=T):
    D = []
    machineFunctionCount=len(machines)
    for w in range(waferCount):
       D.append([])
       for m in range(machineFunctionCount):
          D[w].append([])
          for mID in range(machines[m]["quantity"]):
             D[w][m].append([])
             for s in range(machines[m]["capacity"]):
                D[w][m][mID].append([])
                for t in range(T):
                   D[w][m][mID][s].append(0)
    return D

def main():
    fileName = "sample1.txt"
    wafers = importSample(fileName)
    D = generateDecisionMatrix()

    Dwafers = []
    for i in range(waferCount):
       Dwafers.append([])

     
        
    

if __name__ == "__main__":
    main()