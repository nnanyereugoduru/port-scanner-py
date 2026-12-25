import socket




def scan(host, ports):
    try:
       for port in range(ports):
           s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
           s.settimeout(0.1)
           result = s.connect_ex((host,port)) 
           if result == 0:
               print("open",port)
    except:
        pass
    
scan("10.0.0.244",1024)

print(socket.gethostbyname(socket.gethostname())) # find current network ip