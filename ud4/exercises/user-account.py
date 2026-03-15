class UserAccount:
    def __init__(self,username,uid,gid,home,shell):
        self.username = username
        self.uid = uid
        self.gid = gid
        self.home = home
        self.shell = shell

    def is_system_user(self):
        return 0 < int(self.uid) < 1000

    def __str__(self):
        return f"UserAccount(username={self.username}, uid={self.uid}, gid={self.gid}, home={self.home}, shell={self.shell})"

user_data = input()
passwd_arr = []
if __name__ == '__main__':
    while user_data:
        passwd_arr.append(user_data)
        user_data = input()

    for user in passwd_arr:
        user_args = user.split(':')
        user_obj = UserAccount(user_args[0],user_args[2],user_args[3],user_args[4],user_args[5])
        print(user_obj)
        print(f"És usuari del sistema: {user_obj.is_system_user()}")
        print(f"Format /etc/passwd:{user_args[0]}:{user_args[2]}:{user_args[3]}:{user_args[4]}:{user_args[5]}")
        print()
