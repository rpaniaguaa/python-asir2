
import argparse
import subprocess
import os
import sys
import yaml

def get_parse():
	parse = argparse.ArgumentParser()
	parse.add_argument("interface",type=str,nargs='?')
	parse.add_argument("--dynamic",action="store_true")
	parse.add_argument("-f","--force",action="store_true")
	parse.add_argument("-r","--restore",type=str,nargs=1)
	return parse
	

def find_file(file):
	return os.path.isfile(file)
	 

def create_backup(file):
	subprocess.run(['cp',file,f"{file}.bk"],text=True)
	

def get_interfaces():
	interfaces = subprocess.run(['ls','/sys/class/net'],capture_output=True,text=True)
	return interfaces.stdout.strip().split('\n')
	

def exists_interface(interface,list_interfaces):
	return interface in list_interfaces

def is_empty_file(file):
	return os.stat(file).st_size == 0

def read_yaml_file(file):
	with open(file,'r') as file:
		data = yaml.safe_load(file)
		
	return data

def choose_option():
	opcion = input("Quiere aplicar estos cambios [s/n]: ")
	return opcion.lower() == 's'

def apply_changes():
	subprocess.run(['sudo','netplan','apply'],text=True)
	

def restore_file(file_src,file_dest):
	subprocess.run(['mv',file_src,file_dest],text=True)

def create_structure():
	structure={
		'network':{
			'version':2,
			'ethernets':{
				
			}
		}
	}
	
	return structure

		

def dynamic_conf(interface,structure,file_path):
	dhcp_interface={interface:{'dhcp4':True}}
		
	if is_empty_file(file_path):
			with open(file_path,'w') as file:
				structure['network']['ethernets'].update(dhcp_interface)
				yaml.dump(structure,file,indent=2)
				apply_changes()

	else:
			data = read_yaml_file(file_path)
			
			if interface not in data['network']['ethernets']:
				data['network']['ethernets'].update(dhcp_interface)
		
			with open(file_path,'w') as file:
				yaml.dump(data,file,indent=2)
				apply_changes()
		

		
	

if __name__ == '__main__':
	
	netplan_file='/etc/netplan/00-installer-config.yaml'
	parse = get_parse()
	args = parse.parse_args()
	intfcs = get_interfaces()
	 
	if os.geteuid() != 0:
		print("No se puede acceder al fichero: permiso denegado")
		sys.exit(1)
		
		
	if not find_file(f"{netplan_file}.bk"):
		create_backup(netplan_file)
		
	if not args.interface and args.restore:
		if choose_option():
			print("restaurando...")
			restore_file(args.restore[0],netplan_file)
		else:
			sys.exit(1)
		
	elif not exists_interface(args.interface,intfcs):	
		print(f"Error: La interfaz {args.interface} no existe")
		sys.exit(1)


	if args.interface and args.dynamic:
		
		if args.force:
			structure = create_structure()
			dynamic_conf(args.interface,structure,netplan_file)
			
		elif choose_option():
			structure = create_structure()
			dynamic_conf(args.interface,structure,netplan_file)
			
		else:
			sys.exit(1)