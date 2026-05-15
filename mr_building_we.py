from collections import defaultdict
import sys

def map_function(line):
    parts = line.strip().split(',')
    if len(parts) >= 9:
        building = parts[2]
        status = parts[8]
        if status in ('WARNING', 'ERROR'):
            yield (building, 1)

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
    for k, v in reduced:
        print(f"{k}\t{v}")

if __name__ == '__main__':
    main(sys.argv[1])