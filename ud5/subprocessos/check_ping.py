import subprocess
import argparse
import platform

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("ip",type=str,nargs='?',default='localhost')
    return parse

def get_os():
    return platform.system()

def is_there_connectivity(ip):
    if get_os() == 'Linux':
        ping_ip = subprocess.run(['ping','-c1',ip],capture_output=True,text=True,timeout=5)
    elif get_os() == 'Windows':
        ping_ip = subprocess.run(['ping','-n','1',ip],capture_output=True,text=True,timeout=5)
      
    return ping_ip.returncode

if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()

    if is_there_connectivity(args.ip) == 0:
        print(f"{args.ip}: Active")
    else:
        print(f"{args.ip}: Inactive")
        

