import json
import argparse

def get_prigroup(groups,uid,dicc):
    with open(groups) as f:
        for line in f:
            group_info = line.strip().split(":")
            if group_info[2] == uid:
                dicc['prigroup']=(group_info[0],uid)

def get_secgroups(groups,user,dicc):
    dicc['secgroup'] = []
    with open(groups) as f:
        for line in f:
            group_info = line.strip().split(":")
            members = group_info[3].split(",")
            if user in members:
                dicc['secgroup'].append((group_info[0],group_info[2]))


class ReadUsersGroups:
    def __init__(self,users,groups):
        self.users = users
        self.groups = groups
        self.users_arr = []

    def create_dicc(self):
        with open(self.users) as f:
            for line in f:
                dicc = {}
                user_info = line.strip().split(":")

                dicc['user']=user_info[0]
                dicc['uid']=user_info[2]

                get_prigroup(self.groups,user_info[3],dicc)
                get_secgroups(self.groups,user_info[0],dicc)

                self.users_arr.append(dicc)

    def show_dicc(self):
        users.create_dicc()

        for line in range(len(self.users_arr)):
            print(f"Username: {self.users_arr[line]['user']}")
            print(f"UID: {self.users_arr[line]['uid']}")
            print(f"Primary Group: {self.users_arr[line]['prigroup'][0]} (GID: {self.users_arr[line]['prigroup'][1]})")
            join_groups = [f"{group} (GID: {gid})" for group, gid in self.users_arr[line]['secgroup']]
            print(f"Secondary Groups: {', '.join(join_groups)}")
            print()
    
    def show_json_format(self):
        users.create_dicc()
        with open(args.output[0],'w') as file:
            json.dump(self.users_arr,file,indent=3)

    
if __name__ == '__main__':
    passwd="\\\\wsl.localhost\\Ubuntu\\etc\\passwd"
    groups="\\\\wsl.localhost\\Ubuntu\\etc\\group"

    parse = argparse.ArgumentParser()
    parse.add_argument("-o","--output",nargs=1)
    args = parse.parse_args()

    users = ReadUsersGroups(passwd,groups)
    
    if args.output:
        users.show_json_format()
    else:
        users.show_dicc()
