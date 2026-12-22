# Global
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

import datetime
import csv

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


# Level 3

def detect_high_traffic(records, thresholds):
  totalN = {"R1":0, "R2":0, "R3":0} # total number of entries
  highN = {"R1":0, "R2":0, "R3":0} # value of entries above the high threshold
  maxValues = {"R1":None, "R2":None, "R3":None}
  maxDates = {"R1":None, "R2":None, "R3":None}
  maxHours = {"R1":None, "R2":None, "R3":None}

  for record in records:
    road_id = record["road_id"]
    vehicles = int(record["vehicles"])
    date = record["date"]
    hour = int(record["hour"])

    totalN[road_id] += 1

    if vehicles > thresholds[road_id]:
      highN[road_id] += 1

    # check whether max is already set
    if maxValues[road_id] == None:
      maxValues[road_id] = vehicles
      maxDates[road_id] = date
      maxHours[road_id] = hour
    # check whether current entry is higher than max
    elif vehicles > maxValues[road_id]:
      maxValues[road_id] = vehicles
      maxDates[road_id] = date
      maxHours[road_id] = hour
    elif vehicles == maxValues[road_id]:
       # in case of equal vehicle count, keep earliest entry
       if (date < maxDates[road_id]) or (date == maxDates[road_id] and hour < maxHours[road_id]):
          maxDates[road_id] = date
          maxHours[road_id] = hour

  high_traffic = {}
  for road_id in roads:
    # no vehicles measured
    if totalN[road_id] == 0:
      high_traffic[road_id] = {
        "high_traffic_count": 0,
        "high_traffic_percentage": None,
        "max_date": None,
        "max_hour": None
      }
    else:
      percentage = (highN[road_id] / totalN[road_id]) * 100.0
      high_traffic[road_id] = {
        "high_traffic_count": highN[road_id],
        "high_traffic_percentage": percentage,
        "max_date": maxDates[road_id],
        "max_hour": maxHours[road_id]
      }

  return high_traffic

def moving_average(values, window_size):
  if not values:
    raise ValueError("values must not be empty.")

  if not (1 <= window_size <= len(values)):
     raise ValueError("window_size must be between 1 and len(values)")

  n = len(values)
  averages = []
  for window_end in range(window_size - 1, n):
    window_start = window_end - window_size + 1
    window = values[window_start : window_end +1] # slicing the list
    averages.append(averageTraffic(window))

  return averages

#print(moving_average([100, 150, 200, 180, 120], 3))
   