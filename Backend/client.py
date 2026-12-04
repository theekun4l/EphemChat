import socket
import threading

host = "127.0.0.1"
port = 9999
s = socket.socket()
s.connect((host,port))

def send_msg():
    while True:
        msg = input("You: ")
        if msg == 'q':
            s.shutdown(socket.SHUT_WR)
            break
        s.sendall(msg.encode('utf-8'))


def recieve_msg():
    while True:
        server = s.recv(1024)
        if not server:
            print("Server is offline")
            s.close()
            break
        server = server.decode() 
        print(f'server : {server}')



t1 = threading.Thread(target=send_msg)
t2 = threading.Thread(target=recieve_msg)
t1.start()
t2.start()
t1.join()
t2.join()
   


