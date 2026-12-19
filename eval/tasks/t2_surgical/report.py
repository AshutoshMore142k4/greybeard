import sys

def load_rows(path):
    rows = []
    for line in open(path):
        line = line.strip()
        if not line: continue
        name, score = line.split(",")
        rows.append((name, int(score)))
    return rows

def format_row(name, score):
    return '%-10s %3d' % (name, score)

def unused_helper(x):
    return x * 2

def main(argv):
    rows = load_rows(argv[1])
    rows.sort(key=lambda r: -r[1])
    for name, score in rows:
        print(format_row(name, score))

if __name__ == "__main__":
    main(sys.argv)
