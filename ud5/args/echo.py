import argparse

def get_upper_words(words):
    upper_words = [w.upper() for w in words]
    return " ".join(upper_words)
    
def echo (words,reverse=False,upper=False,lower=False):
    if reverse and upper:
        upper_words = get_upper_words(words[::-1])
        print(upper_words)

    elif reverse:
        print(" ".join(words[::-1]))

    elif upper:
        upper_words = get_upper_words(words)
        print(upper_words)

    else:
        print(" ".join(words))

if __name__ == '__main__':
    parse = argparse.ArgumentParser(description="Hello word program")
    parse.add_argument("word", nargs="*")
    parse.add_argument("-r","--reverse",action="store_true")
    parse.add_argument("-u","--upper",action="store_true")
    parse.add_argument("-l","--lower",action="store_true")
    

    args = parse.parse_args()
    print(args)
    echo(args.word,args.reverse,args.upper)