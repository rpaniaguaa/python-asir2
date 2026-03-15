import os
import argparse
import subprocess
import csv

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("action",choices=["add","list"],type=str)
    parse.add_argument("title", type=str, nargs='?',)
    parse.add_argument("-d","--description",type=str,default="")
    parse.add_argument("-p","--priority",type=int,default=1)
    return parse


class ToDoTasks:
    def __init__(self,file,args):
        self.file = file
        self.args = args
    
    def read_task(self):
        count=0
        with open(self.file, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(f"{count}:P{row['priority']} - {row['title']} - {row['description']}") 
                count+=1
    
    def order_by_priority(self):
        array = []
        count=0
        with open(self.file,mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                row['priority'] = int(row['priority'])
                array.append(row)

        dict_ordered = sorted(array, key=lambda x: x['priority'])               
        
        for dic in dict_ordered:
            print(f"{count}: P{dic['priority']} - {dic['title']} - {dic['description']}")
            count+=1

    def add_task(self,title,description,priority):
        with open (self.file,'a') as file:
            file.write(f"{priority},{title},{description}\n")

if __name__ == '__main__':
    file="./.todo.csv"
    parse = get_parse()
    args = parse.parse_args()

    task = ToDoTasks(file,args)

    if not os.path.isfile(file):
        with open(file,'w') as file:
            file.write('')
    else:

        if args.action == "add":
            task.add_task(args.title,args.description,args.priority)

        elif args.action == "list":
            task.order_by_priority()
