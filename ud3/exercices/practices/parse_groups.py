'''
Crea un programa que reba les línies del fixer /etc/group per entrada estàndard i 
cree un diccionari amb els grups de cada usuari.

El programa ha de llegir les línies fins que l'usuari introduïsca una línia buida.
'''
import json
def separate_groups(keep_text,arr_groups):
    groups = keep_text.split(":")
    arr_groups.append(groups[0])

def get_users(keep_text,arr_users):
    users = keep_text.split(":")
    users_gotten = users[3].split(",")
    for user in users_gotten:
        if user != '' and user not in arr_users:
            arr_users.append(user)

def append_users_and_groups_in_dicc(arr_users,dicc_groups,arr_groups,text):
    for user in arr_users:
        if user not in dicc_groups:
            dicc_groups[user] = []
            for group in arr_groups:
                if group in text:
                    dicc_groups[user].append(group)
        elif user in dicc_groups:
            for group in arr_groups:
                if group in text and user in text:
                    dicc_groups[user].append(group)

def read_dicc(dicc_groups):
    for user, groups in dicc_groups.items():
        print(user, groups)
        

if __name__ == '__main__':
    dicc_groups = {}
    text = input()
    arr_groups = []
    arr_users = []
    
    while text != "":
        separate_groups(text,arr_groups)
        get_users(text,arr_users)
        append_users_and_groups_in_dicc(arr_users,dicc_groups,arr_groups,text)
        text = input()

    print(json.dumps(dicc_groups,indent=4))
