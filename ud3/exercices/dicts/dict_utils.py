def merge_dicts(dicc1,dicc2):
    dicc1.update(dicc2)
    return dicc1

if __name__ == '__main__':
    dicc1 = {
    'a':1,
    'b':2,
    'c':3
    }

    dicc2 = {
        'd':4,
        'e':5,
        'f':6
    }

    join_dicts = merge_dicts(dicc1,dicc2)
    print(join_dicts)
