import socket
import threading

#creating socket
def create_socket():
    global s , host , client
    s = socket.socket()
    host = ""
    client = 9999

#binding ports
def bind_ports():
    s.bind((host,client))
    s.listen(5)

#client handling
def handle_client(conn,addr):
    print('connected by adddress: ',addr)
    while True:
        data = conn.recv(1024)

        if not data:
            print("Client disconnected")
            break
        
        broadcast(data,conn)

    conn.close()
    clients.remove(conn)


#message broadcast
def broadcast(message,sender):
    for client in clients:
        if client != sender:
            client.sendall(message)
            

def main():
    global clients 
    clients = [] #number of clients connected at a time list
    create_socket()
    bind_ports()
    while True:
        conn,addr = s.accept()
        clients.append(conn)
        t1 = threading.Thread(target=handle_client,args=(conn,addr))
        t1.start()
main()