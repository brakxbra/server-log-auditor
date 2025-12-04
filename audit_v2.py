import re

name = 'server_log.txt'
try:
    fhandle = open(name)
except:
    print("File not found")
    quit()

ipcounts = dict()
ecounts = dict()

for line in fhandle:
    line = line.rstrip()
    ip_match = re.findall('^([0-9.]+)', line)
    if len(ip_match) > 0:
        ip = ip_match[0]
        ipcounts[ip] = ipcounts.get(ip, 0) + 1

    status_match = re.findall('" ([0-9]+)', line)
    if len(status_match) > 0:
        code = status_match[0]
        ecounts[code] = ecounts.get(code, 0) + 1

print("IPs:", ipcounts)
print("Error codes:", ecounts)
