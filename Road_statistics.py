#Level 1

traffic = [85, 67, 36, 85, 76]
traffic_tresholds = {'R1': 150, 'R2': 300, 'R3': 70}

def totalVehicles(vehicles):
    total_vehicles = 0
    for vehicle in vehicles:
        total_vehicles += vehicle
    return total_vehicles

def averageTraffic(vehicles):
    return totalVehicles(traffic) / len(vehicles)

def maximumTraffic(vehicles):
    maximum = vehicles[0]
    for vehicle in vehicles:
        if vehicle > maximum:
            maxiumum = vehicle
    return maximum

def minimumTraffic(vehicles):
    minimum = vehicles[0]
    for vehicle in vehicles:
        if vehicle < minimum:
            minimum = vehicle
    return minimum

#Level 2

import csv

def loadTrafficData(filename):
    output_dict
    with open(filename, mode='r', newline='', encoding='utf-8') as file:
        #read the csv in the file in reading mode
        reader = csv.reader(file)
    
        #skip the header row
        header = next(reader) 
        
        for row in reader:
            
            

def countHighTraffic(vehicles, treshold):
    return totalVehicles(vehicles) > traffic_treshold[treshold]