import socket
print("AJDE")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("localhost", 8080))
s.listen()


conn, addr = s.accept()
data = conn.recv(1024)
print(data.decode(errors="ignore"))
# response_bytes = b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n<html><body><h1>Hello, World!</h1></body></html>"
body = b"<html><body><h1>Hello, World!</h1></body></html>"
response_bytes = (
    b"HTTP/1.1 200 OK\r\n"
    b"Content-Type: text/html\r\n"
    b"Content-Length: " + str(len(body)).encode() + b"\r\n"
    b"\r\n"
    + body
)
conn.sendall(response_bytes)
conn.close()
s.close()