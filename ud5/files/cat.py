import argparse
import os
def create_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("file",nargs='+',type=str)
    return parse

def get_file(file):
    with open(file,'r') as f:
        content = f.read()
        print(content)

def check_file(file):
    count=0
    for f in file:
        if not os.path.exists(f):
            print(f"Error: '{f}' no such file")
            print()
        else:
            print(f"==== {f} ====")
            count+=1
            print("Contingut del fitxer",count)
            print()

if __name__ == '__main__':
    parse = create_parse()
    args = parse.parse_args()

    if len(args.file) == 1:
        get_file(args.file[0])
    else:
        check_file(args.file)


