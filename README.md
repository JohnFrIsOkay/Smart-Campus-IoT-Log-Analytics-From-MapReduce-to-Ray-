
# MiniProject 2 – MapReduce & Ray Scripts

This repository contains four Python scripts for the Comp3006J MiniProject 2:
- Three MapReduce‑style baseline analytics (manual implementation, no external library)
- One Ray‑based parallel abnormal device detection

## Requirements

- Python 3.7+
- [Ray](https://docs.ray.io/en/latest/ray-overview/installation.html) (for `ray_abnormal.py`)
- No extra dependencies for the MapReduce scripts (they use only `collections` and `sys`)

Install Ray:
```bash
pip install ray
```

## Dataset Format

All scripts expect a **CSV‑like file** with the following columns (same order as in the project description):

```
timestamp,device_id,building,floor,room,sensor_type,event_type,value,status,battery_level
```

Example row:
```
2026-04-10T09:15:22Z,D023,Library,2,R204,temperature,reading,27.8,OK,74
```

If your file has a header row, remove it or skip it in the code.

## Scripts and Usage

### 1. `mr_sensor_count.py`
Counts the number of log records per sensor type.  
**Output:** `sensor_type    count` (sorted descending by count)

```bash
python mr_sensor_count.py <dataset.csv>
```

### 2. `mr_building_we.py`
Counts records with `status = WARNING` or `ERROR` per building.  
**Output:** `building    count`

```bash
python mr_building_we.py <dataset.csv>
```

### 3. `mr_top_devices.py`
Finds the top‑10 most active devices (by number of log records).  
**Output:** `device_id    count`

```bash
python mr_top_devices.py <dataset.csv>
```

### 4. `ray_abnormal.py`
Detects abnormal devices using parallel Ray tasks.  
A device is abnormal if at least one condition holds:
- battery level < 20
- `status = ERROR` in ≥3 records
- temperature > 32 in ≥3 records

**Output:** CSV lines `device_id,building,reason`

```bash
python ray_abnormal.py
```

> **Note:** The input filename is hardcoded as `Comp3006J MiniProject 2 Dataset.csv`.  
> Change the file name inside `ray_abnormal.py` (line `with open('...', 'r')`) if needed.

## Customisation

- **Column indexes** – If your dataset has a different column order, adjust indices in the MapReduce scripts (e.g. `parts[5]` for sensor type, `parts[2]` for building, etc.) and in `ray_abnormal.py` (tuple unpacking order).
- **Ray parallelism** – Change `num_partitions` in `ray_abnormal.py` to match your CPU cores.

## Output Examples

**`mr_sensor_count.py`**
```
temperature	24500
motion	    18100
humidity	13600
energy	    9200
```

**`ray_abnormal.py`**
```
device_id,building,reason
D044,Library,low battery
D087,Science,repeated high temperature
D211,Engineering,repeated errors
```

## Environment Recording

For the project report, note the environment where you ran the scripts:
- Local machine / cloud VM (specify instance type if applicable)
- OS, CPU, RAM
- Python version (`python --version`)
- Ray version (`ray --version`)
