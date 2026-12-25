import socket
import threading

def scanPort(host, port):
    with socket.socket() as s:
        s.settimeout(0.2)
        result = s.connect_ex((host,port))
        if result == 0:
            print("open",port)
      
def scan(host,start,end):
    for i in range(start,end):
        threading.Thread(target=scanPort, args=(host,i)).start()
    
                
scan("10.0.0.244",50,1024)

print(socket.gethostbyname(socket.gethostname())) # find current network ip