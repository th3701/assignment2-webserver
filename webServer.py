
from socket import *
# In order to terminate the program
import sys

def webServer(port=13331):
  serverSocket = socket(AF_INET, SOCK_STREAM)
  serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

 
  serverSocket.bind(("", port))
  serverSocket.listen(1)

  while True:
    print("Ready to serve...")
    connectionSocket, addr = serverSocket.accept()

    try:
      message = connectionSocket.recv(1024).decode()
      filename = message.split()[1]

      f = open(filename[1:], "rb")

      outputdata = b"HTTP/1.1 200 OK\r\n"
      outputdata += b"Server: TiffanyServer\r\n"
      outputdata += b"Connection: close\r\n"
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"\r\n"

      for i in f:
        outputdata += i

      connectionSocket.send(outputdata)
      connectionSocket.close()

    except Exception as e:
      body = b"<html><body><h1>404 Not Found</h1></body></html>"

      outputdata = b"HTTP/1.1 404 Not Found\r\n"
      outputdata += b"Server: TiffanyServer\r\n"
      outputdata += b"Connection: close\r\n"
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"\r\n"
      outputdata += body

      connectionSocket.send(outputdata)
      connectionSocket.close()

if __name__ == "__main__":
  webServer(13331)
