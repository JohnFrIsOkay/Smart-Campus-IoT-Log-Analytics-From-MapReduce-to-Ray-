import ray
import csv
from collections import defaultdict

@ray.remote
def detect_partition(rows):
    stats = defaultdict(lambda: {'building': '', 'err_cnt': 0, 'hot_cnt': 0, 'low_batt': False})
    for row in rows:
        (ts, device, building, floor, room, sens_type, event, value, status, batt) = row
        d = stats[device]
        d['building'] = building
        try:
            if float(batt) < 20:
                d['low_batt'] = True
        except: pass
        if status == 'ERROR':
            d['err_cnt'] += 1
        if sens_type == 'temperature':
            try:
                if float(value) > 32:
                    d['hot_cnt'] += 1
            except: pass
    abnormal = []
    for dev, info in stats.items():
        reasons = []
        if info['low_batt']: reasons.append('low battery')
        if info['err_cnt'] >= 3: reasons.append('repeated errors')
        if info['hot_cnt'] >= 3: reasons.append('repeated high temperature')
        if reasons:
            abnormal.append((dev, info['building'], ', '.join(reasons)))
    return abnormal

def main():
    ray.init()
    with open('Comp3006J MiniProject 2 Dataset.csv', 'r') as f:
        reader = csv.reader(f)
        all_rows = list(reader)
    # 分片
    num_partitions = 4
    size = len(all_rows) // num_partitions
    partitions = [all_rows[i:i+size] for i in range(0, len(all_rows), size)]
    futures = [detect_partition.remote(p) for p in partitions]
    results = ray.get(futures)
    # 合并去重
    final = {}
    for part in results:
        for dev, bld, reason in part:
            if dev not in final:
                final[dev] = (bld, set())
            final[dev][1].update(reason.split(', '))
    print("device_id,building,reason")
    for dev, (bld, reasons) in final.items():
        print(f"{dev},{bld},{', '.join(sorted(reasons))}")
    ray.shutdown()

if __name__ == '__main__':
    main()