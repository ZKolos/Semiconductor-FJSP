from setUp import machines, waferCount, flow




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

     
        
    

if __name__ == "__main__":
    main()