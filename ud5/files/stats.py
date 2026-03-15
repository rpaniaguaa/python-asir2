import argparse
import os

def get_args(path):
    for arg in path:
        if not os.path.exists(arg):
            print(f"{arg}: No existe")
        elif os.path.isfile(arg):
            print(f"{arg}: File")
        elif os.path.isdir(arg):
            print(f"{arg}: Directory")


if __name__ == '__main__':
    parse = argparse.ArgumentParser()
    parse.add_argument("file",nargs='+',type=str)
    args = parse.parse_args()

    get_args(args.file)


    
