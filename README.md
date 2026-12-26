# Traffic Flow Analyzer

**Group members:** Raphael Jones, Luka Pupovac, Simon Wimmer

**Completed levels:**
- Level 1: Basic Traffic Analysis
- Level 2: Traffic Data Management
- Level 3: High-Traffic Detection and Moving Averages

## Overview
Python script for analyzing hourly vehicle counts across three monitoring points ('R1': City Center Road, 'R2': Ring Road, 'R3': Residential Road).

## Run
    python main.py
    python tests.py
Run both commands inside the project folder.

## Features
### Level 3
#### Time Complexity of moving_average
'n' observations and window size 'k':
- Calculating the sum of the first window takes O(k) time.
- Sliding the window across the remaining n - k positions performs one subtraction, one addition, and one division per step, taking O(n - k) time.
- Total time complexity is **O(k) + O(n - k) = O(n)** (linear in the number of measurements 'n' and independent of 'k'), compared to O(nk) if each window sum were recomputed from scratch.
