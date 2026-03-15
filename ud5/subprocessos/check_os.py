import subprocess
import platform

get_os_type =platform.system()

if get_os_type == 'Windows':
        subprocess.run(['systeminfo'],text=True)
elif get_os_type == 'Linux':
        subprocess.run(['uname','-a'],text=True)
else:
    print("No se reconoce el sistema")

