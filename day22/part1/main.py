PRUNE = 0xFFFFFF
ITERATIONS = 2000

def transform(secret):
    secret = ((secret << 6) ^ secret) & PRUNE
    secret = ((secret >> 5) ^ secret) & PRUNE
    secret = ((secret << 11) ^ secret) & PRUNE
    return secret

def compute_final_value(start, sequences, value_index):
    if start in value_index:
        origin, idx = value_index[start]
        val = sequences[origin][idx]
        for _ in range(ITERATIONS - idx):
            val = transform(val)
        return val
    else:
        current = start
        seq = []
        while len(seq) < ITERATIONS:
            if current in value_index:
                # Instead of appending known suffix — run from current
                val = current
                remaining = ITERATIONS - len(seq)
                for _ in range(remaining):
                    seq.append(val)
                    value_index[val] = (start, len(seq)-1)
                    val = transform(val)
                break
            seq.append(current)
            value_index[current] = (start, len(seq) - 1)
            current = transform(current)
        sequences[start] = seq
        return seq[-1]

def process_file(file_path):
    with open(file_path) as f:
        numbers = [int(line.strip()) for line in f if line.strip().isdigit()]

    sequences = {}
    value_index = {}
    total = 0

    for number in numbers:
        secret = number
        for _ in range(ITERATIONS):
            secret = transform(secret)
        # total += compute_final_value(number, sequences, value_index)
        total += secret

    return total

# For local test
if __name__ == "__main__":
    print("Total sum:", process_file(r"C:\code\AdventOfCode2024\day22\input.txt"))
