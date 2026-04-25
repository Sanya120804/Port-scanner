import socket

target = input("Enter IP:")
print("Scanning target:", target)
for port in range(1, 101):  # scan first 100 ports
	s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	socket.setdefaulttimeout(0.5)
	result = s.connect_ex((target, port))
	if result == 0:
		print(f"Port {port} is open")
		s.close()