import datetime
import csv

# Global (as few as possible for the love of God)
roads = ["R1", "R2", "R3"]
traffic_tresholds = {'R1': 150, 'R2': 300, 'R3': 70}

#Level 1

traffic = [85, 67, 36, 85, 76]

def totalVehicles(vehicles):
    total_vehicles = 0
    for vehicle in vehicles:
        total_vehicles += vehicle
    return total_vehicles

def averageTraffic(vehicles):
    if len(vehicles) == 0:
       raise ValueError("vehicles must not be empty")
    return totalVehicles(vehicles) / len(vehicles)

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

#Checker functions
def checkDates(datum):
  invalid = False
  try:
    datetime.date.fromisoformat(datum["date"])
  except ValueError:
    invalid = True
  return invalid
  
def checkHour(datum):
  hour = int(datum["hour"])
  invalid = (hour > 23 or hour < 0) or (hour % 1 != 0)
  return invalid  

def checkRoadID(datum):
  road_id = datum["road_id"]
  invalid = not (road_id == "R1" or road_id == "R2" or road_id == "R3")
  return invalid

def checkVehicleCounts(datum):
  num = datum["vehicles"]
  invalid = (num < 0)
  return invalid

#load traffic data and validate with the checkers

def loadTrafficData(filename):
    records = []#records[i] is a dictionary with entries equal to the input's headers
    with open(filename, mode='r', newline='', encoding='utf-8') as file:
        rejected_count = 0
        reader = csv.DictReader(file)         #read the csv in the file in reading mode

        for row in reader:
          invalid  = checkDates(row) or checkHour(row) or checkRoadID(row) or checkVehicleCounts(row) #if ANY is invalid, it's invalid
          if(not invalid):
             records.append(row)#only include if valid
          else: 
            rejected_count += 1

    return (records, rejected_count)

#gets records for each road
def mapToRoad(records):#sorts records by road
  recordsByRoad = {}
  recordsByRoad["R1"] = []#initializes each key's value to an empty list for clarity
  recordsByRoad["R2"] = []
  recordsByRoad["R3"] = []

  for datum in records: #each record gets checked and matched against R1, R2, & R3 
    road_id = datum.pop("road_id", None)

    if(road_id == "R1"):
      recordsByRoad["R1"].append(datum)    
      
    elif(road_id == "R2"):
      recordsByRoad["R2"].append(datum)    
      
    elif(road_id == "R3"):
      recordsByRoad["R3"].append(datum)

  return recordsByRoad
  
#obtain analysis
def analyzeRoadData(recordsByRoad, road_id):
  analysisData = {}
  dataToAnalyze = recordsByRoad[road_id]#gets the data for a single road

  analysisData["observation_count"] = len(dataToAnalyze)

  vehicle_counts = [float(value["vehicles"]) for value in recordsByRoad]#placeholder for the list of vehicle counts

  analysisData["total"] = totalVehicles(vehicle_counts)

  #handle empty inputs with try and except (if it throws an error, the value for the key is None)
  try:
    analysisData["average"] = averageTraffic(vehicle_counts)
  except:
    analysisData["average"] = None

  try:
    analysisData["maximum"] = maximumTraffic(vehicle_counts)
  except:
    analysisData["maximum"] = None

  try:
    analysisData["minimum"] = minimumTraffic(vehicle_counts)
  except:
    analysisData["minimum"] = None

  return analysisData

#generate summary tables
def generateSummaryTable(road_id, analysisData):
  keys = ["observation_count", "total", "average", "maximum", "minimum"]
  for key in keys:
    print(key + ": ", analysisData[key])
