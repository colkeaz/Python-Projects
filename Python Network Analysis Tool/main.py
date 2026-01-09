import socket

#IP address to scan
target_ip = "192.168.18.41"

print(f"Scanning {target_ip} for open ports...")

#Loop to ports 1-1024
#range(start, stop); we stop at 1024
for port in range(1,1025):

    #1.Create a socket object
    #socket.AF_INET = IPv4 , socket.SOCK_STREAM  = TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    #2.Set Time out (Optional)
    sock.settimeout(0.05)

    #3. connect
    #connect_ex returns 0 if it's successful(OPEN)
    #returns an error indicator (non-zero) if it fails (Closed/Filtered)
    result = sock.connect_ex((target_ip, port))

    #4. If it Connects then it prints that the port is open.
    if result == 0:
        print(f"Port {port} is open")

    #5. CLose the socket to avoid data leak.
    sock.close()

print("Scan Complete")