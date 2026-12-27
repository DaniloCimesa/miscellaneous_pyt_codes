import socket

website = input("Enter website URL: ")

ip = socket.gethostbyname(website)
print(f"The IP address of {website} is: {ip}")