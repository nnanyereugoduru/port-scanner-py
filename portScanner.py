import socket
import threading
import json
import os
from datetime import datetime
FILEPATH = r'\open_ports.json' # replace this with your desired file path
open_ports = []

def scan_port(host,port):   
    with socket.socket() as s: #used to close
        s.settimeout(0.2)
        result = s.connect_ex((host,port))
        if result == 0:
            open_ports.append(port)  

def scan(host, start, end):
    for i in range(start, end+1):
        threading.Thread(target=scan_port, args=(host,i)).start()
    save()
        
def save():
    if os.path.exists(FILEPATH):
        with open(FILEPATH,"r") as f:
            data = json.load(f)
    else: 
        data = {}
    timesatamp = datetime.now().isoformat(timespec="seconds")
    data[timesatamp] = open_ports

    with open(FILEPATH, "w") as f:
        json.dump(data, f, indent=4)

print("working...")  
scan("10.0.0.244",1,1024)            
# use ipconfig in terminal also
print(socket.gethostbyname(socket.gethostname())) # find current network IP