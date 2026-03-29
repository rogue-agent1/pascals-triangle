import argparse

def main():
    p = argparse.ArgumentParser(description="Pascal's triangle")
    p.add_argument("-n", "--rows", type=int, default=10)
    p.add_argument("--mod", type=int, default=0, help="Show values mod N")
    args = p.parse_args()
    row = [1]
    w = len(str(2 ** args.rows))
    for i in range(args.rows):
        vals = [v % args.mod if args.mod else v for v in row]
        print(" " * (args.rows - i) + " ".join(f"{v:>{w}}" for v in vals))
        row = [1] + [row[j] + row[j+1] for j in range(len(row)-1)] + [1]

if __name__ == "__main__":
    main()
