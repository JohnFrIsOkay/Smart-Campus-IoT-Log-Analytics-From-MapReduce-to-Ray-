from collections import defaultdict
import sys

def map_function(line):
    parts = line.strip().split(',')
    if len(parts) >= 7:
        sensor_type = parts[5]   # 根据实际列索引调整
        yield (sensor_type, 1)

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
    for k, v in sorted(reduced, key=lambda x: x[1], reverse=True):
        print(f"{k}\t{v}")

if __name__ == '__main__':
    main(sys.argv[1])