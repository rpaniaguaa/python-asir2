import argparse
import json
import subprocess

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("name",nargs='?')
    return parse


def show_disk():
    args = ["lsblk","--json","-o","NAME,SIZE,FSTYPE,MOUNTPOINTS"]
    show = subprocess.run(args,text=True,capture_output=True)
    return show.stdout

def exist_disk(disk,array):
    return disk in array

class Disk:
    def __init__(self,name,size,fstype,mountpoints):
        self.name = name
        self.size = size
        self.fstype = fstype
        self.mountpoints = mountpoints
    
    def get_disk(self):
        return f"{self.name} - size: {self.size} - fstype: {self.fstype} - Mounted on: {self.mountpoints}"

if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()
    result = json.loads(show_disk())

    if not args.name:
        for i in result['blockdevices']:
            ldisk = Disk(i['name'],i['size'],i['fstype'],i['mountpoints'])
            print(ldisk.get_disk())
            
    elif args.name:
        get_disks_name = []
        for i in result['blockdevices']:
            get_disks_name.append(i['name'])
            if i['name'] == args.name:
                ldisk = Disk(i['name'],i['size'],i['fstype'],i['mountpoints'])
                print(ldisk.get_disk())
        
        if not exist_disk(args.name,get_disks_name):
            print(f"Disk '{args.name}' not found")

