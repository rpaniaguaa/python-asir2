import argparse
import json
def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("-o","--output")
    return parse

def read_passwd():
    array = []
    with open('\\\\wsl.localhost\\Ubuntu\\etc\\passwd','r') as file:
        for i in file:
            array.append(tuple(i.strip().split(":")))
    return array

def read_group():
    array = []
    with open('\\\\wsl.localhost\\Ubuntu\\etc\\group','r') as file:
        for i in file:
            array.append(tuple(i.strip().split(":")))
    return array

class ReadGroups:
    def __init__(self,groups):
        self.groups = groups
    
    def find_primary_group(self,gid):
        for i in range(len(self.groups)):
            if self.groups[i][2] == gid:
                return self.groups[i][0]

    def find_secondary_groups(self,user):
        secondary_groups="" 
        for i in range(len(self.groups)): 
            if user in self.groups[i][3].split(","):
                secondary_groups+=f"{self.groups[i][0]} (GID: {self.groups[i][2]}), "
        
        return secondary_groups

class CreateJson:
    def __init__(self,users,groups):
        self.users = users
        self.groups = groups

    def create_user_json(self,file):
        array = []
        for i in range(len(self.users)):
           dicc = {}
           dicc['user']=self.users[i][0]
           dicc['uid']=self.users[i][2]
           dicc['Primary_group']= self.append_primary_group(self.users[i][3])
           dicc['Secondary_group']= self.append_secondary_groups(self.users[i][0])
           array.append(dicc)
        
        with open(file,'w') as file:
            json.dump(array,file,indent=4)
    
    def append_primary_group(self,group_id):
        array = []
        for i in range(len(self.groups)):
            if self.groups[i][2] == group_id:
                array.append(self.groups[i][0])
                array.append(self.groups[i][2])
        return array

    def append_secondary_groups(self,user):
        array = []
        for i in range(len(self.groups)):
            if user in (self.groups[i][3]):
                join_group = [self.groups[i][0],self.groups[i][2]]
                array.append(join_group)       
        return array


if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()
    users = read_passwd()
    groups = read_group()

    user = ReadGroups(groups)
    user_json = CreateJson(users,groups)

    if args.output:
        user_json.create_user_json(args.output)
    else:
        for i in range(len(users)):
            print()
            print(f"Username: {users[i][0]}")
            print(f"UID: {users[i][2]}")
            print(f"Primary group: {user.find_primary_group(users[i][3])} (GID:{users[i][3]})")
            print(f"Secondary groups: {user.find_secondary_groups(users[i][0])}")
            print()
