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

def countHighTraffic(vehicles, treshold):
    return totalVehicles(vehicles) > traffic_treshold[treshold]