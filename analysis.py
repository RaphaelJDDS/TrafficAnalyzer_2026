# Level 3

import base_statistics as bs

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
  for road_id in bs.roads:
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
    averages.append(bs.averageTraffic(window))

  return averages

#print(moving_average([100, 150, 200, 180, 120], 3))

def peak_hour_identification(records):
  peak_hours = {}

  for road_id in bs.roads:
    # create an empty list for each hour of the day
    counts_by_hour = {}
    for hour in range(24):
      counts_by_hour[hour] = []

    # fill the list with the vehicle counts per hour
    for record in records:
      if record["road_id"] == road_id:
        hour = int(record["hour"])
        vehicles = int(record["vehicles"])
        counts_by_hour[hour].append(vehicles)

    peak_hour = None
    peak_average = None

    for hour in range(24):
      hour_counts = counts_by_hour[hour]
      if len(hour_counts) > 0:
        avg = bs.averageTraffic(hour_counts)
        if peak_average is None or avg > peak_average:
          peak_average = avg
          peak_hour = hour

    peak_hours[road_id] = peak_hour

  return peak_hours