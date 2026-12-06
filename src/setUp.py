import random

#machines name, id, capacity pcs, time in hours
machines = [
    { "name": "A",  "id": 0,  "capacity":50,    "time": 1,      "quantity" : 33},
    { "name": "B",  "id": 1,  "capacity": 150,  "time1": 4,   "time2": 3,   "quantity" : 27},
    { "name": "C",  "id": 2,  "capacity": 1,    "time": 0.5,   "quantity" : 9},
    { "name": "D",  "id": 3,  "capacity": 1,    "time": 0.5,    "quantity" : 8},
    { "name": "E",  "id": 4,  "capacity": 1,    "time": 0.5,    "quantity" : 14},
    { "name": "F",  "id": 5,  "capacity": 2,    "time": 1,   "quantity" : 37},
    { "name": "G",  "id": 6,  "capacity": 1,    "time": 0.5,    "quantity" : 10},
    { "name": "H",  "id": 7,  "capacity": 2,    "time": 1,   "quantity" : 23}
]

waferCount = 10
# failureRate = 0.05 optimization needs fix events
flow = [0, 1, 2, 3, 4, 5, 4, 0, 6, 1, 7, 2]

# generate a new set for optimization with given parameters
def generateWafers(count, fileName):
    with open(fileName, "a") as f:
        for i in range(count):
            #init random wafers for opt
            layerCount = random.randrange(30, 80)
            f.write(str(i) + " " + str(layerCount)  + "\n")

def main():
    fileName = "sample1.txt"
    generateWafers(waferCount, fileName)

if __name__ == "__main__":
    main()