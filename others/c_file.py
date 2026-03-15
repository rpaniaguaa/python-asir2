import sys
import argparse
    
parse = argparse.ArgumentParser(prog='cfile',description='Creates a file')
parse.add_argument('-f','--file',required='True',help="Creates a file")
args = parse.parse_args()

if args.file:
    try:
        open(args.file,'x')
    except FileExistsError:
        print(f"Error {args.file} already exists")