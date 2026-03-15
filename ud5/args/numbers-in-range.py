import argparse

def create_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("start",type=int)
    parse.add_argument("end",type=int)
    parse.add_argument("-s","--step",nargs='?',default=1,type=int)
    parse.add_argument("-e","--exclude-end",action='store_true')

    return parse


def get_range(start,end,step,exclude_end):
    
    if not exclude_end:
        for i in range(start,end+1,step):
            print(i,end=" ")
    
    if start > end:
        for i in range(start,end,-step):
            print(i,end=" ")
    else:
        for i in range(start,end+1,step):
            print(i,end=" ")



if __name__ == '__main__': 

    parse = create_parse()

    args = parse.parse_args()
    print(args)
    
    get_range(args.start,args.end,args.step,args.exclude_end)



