import subprocess

process = subprocess.run(['date','+%Y-%m-%d %H:%M:%S'],capture_output=True,text=True)

print(process.stdout)