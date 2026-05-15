from collections import defaultdict
import sys

def map_function(line):
    parts = line.strip().split(',')
    if len(parts) >= 2:
        device_id = parts[1]
        yield (device_id, 1)

def shuffle(mapped_pairs):
    shuffled = defaultdict(list)
    for key, value in mapped_pairs:
        shuffled[key].append(value)
    return shuffled.items()

def reduce_function(key, values):
    return key, sum(values)

def main(input_file):
    mapped = []
    with open(input_file, 'r') as f:
        for line in f:
            for kv in map_function(line):
                mapped.append(kv)
    shuffled = shuffle(mapped)
    reduced = [reduce_function(k, v) for k, v in shuffled]
    # 按计数排序取前10
    top10 = sorted(reduced, key=lambda x: x[1], reverse=True)[:10]
    for device, count in top10:
        print(f"{device}\t{count}")

if __name__ == '__main__':
    main(sys.argv[1])