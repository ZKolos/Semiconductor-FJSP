import random

#machines name, id, capacity pcs, time in hours
machines = [
    { "name": "A_Clean",        "id": 0,  "capacity":50,    "time": 1,      "quantity" : 33},
    { "name": "A_Strip",        "id": 1,  "capacity":50,    "time": 1,      "quantity" : 33},
    { "name": "B_Deposition",   "id": 2,  "capacity": 150,  "time": 4,      "quantity" : 27},
    { "name": "B_Anneal",       "id": 3,  "capacity": 150,  "time": 3,      "quantity" : 27},
    { "name": "C_Thickness",    "id": 4,  "capacity": 1,    "time": 0.5,    "quantity" : 9},
    { "name": "D_Lithography",  "id": 5,  "capacity": 1,    "time": 0.5,    "quantity" : 8},
    { "name": "E_Overlay, CD",  "id": 6,  "capacity": 1,    "time": 0.5,    "quantity" : 14},
    { "name": "E_CD Check",     "id": 7,  "capacity": 1,    "time": 0.5,    "quantity" : 14},
    { "name": "F_Etch",         "id": 8,  "capacity": 2,    "time": 1,      "quantity" : 37},
    { "name": "G_Implant",      "id": 9,  "capacity": 1,    "time": 0.5,    "quantity" : 10},
    { "name": "H_CMP",          "id": 10, "capacity": 2,    "time": 1,      "quantity" : 23}
]

waferCount = 10
# failureRate = 0.05 optimization needs fix events
flow = [0, 2, 4, 5, 6, 8, 7, 1, 9, 3, 10, 4]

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