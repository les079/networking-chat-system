import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 5000


def receive_messages(sock):
    """Background thread: prints all incoming messages from server."""
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                print('Disconnected from server.')
                break
            print(data.decode('utf-8'), end='')
    except ConnectionResetError:
        print('Server closed the connection.')
    finally:
        sock.close()


def main():
    host = HOST
    port = PORT

    # Optional: python client.py <host> <port>
    if len(sys.argv) >= 2:
        host = sys.argv[1]
    if len(sys.argv) >= 3:
        port = int(sys.argv[2])

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))

        # --- RECEIVE USERNAME PROMPT FIRST ---
        prompt = s.recv(1024).decode('utf-8')
        print(prompt, end='')   # this now shows BEFORE you type

        username = input()
        s.sendall((username + '\n').encode('utf-8'))

        # --- NOW start background receive thread ---
        recv_thread = threading.Thread(target=receive_messages, args=(s,), daemon=True)
        recv_thread.start()

        try:
            # main send loop
            while True:
                msg = input()
                if not msg:
                    continue
                s.sendall((msg + '\n').encode('utf-8'))
                if msg == '/quit':
                    break

        except (KeyboardInterrupt, EOFError):
            try:
                s.sendall(b'/quit\n')
            except OSError:
                pass


if __name__ == '__main__':
    main()
