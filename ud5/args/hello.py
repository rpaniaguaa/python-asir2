import argparse

parse = argparse.ArgumentParser(description="Hello word program")
parse.add_argument("username",default="World", nargs="?")
args = parse.parse_args()

print(f"Hello, {args.username} !")
