import socket
import threading

print("server.py is running…")

HOST = '127.0.0.1'   # change to '0.0.0.0' if you want remote machines to connect
PORT = 5000

# group_name -> set of (conn, username)
groups = {'general': set()}
groups_lock = threading.Lock()


def broadcast(group, message, exclude_conn=None):
    """Send a message to all clients in a given group."""
    with groups_lock:
        conns = list(groups.get(group, set()))
    for conn, _ in conns:
        if conn is exclude_conn:
            continue
        try:
            conn.sendall(message.encode('utf-8'))
        except OSError:
            # ignore broken connections during send
            pass


def handle_client(conn, addr):
    """Handle one connected client."""
    try:
        # --- Login / username ---
        conn.sendall(b'Enter your username: ')
        username = conn.recv(1024).decode('utf-8').strip()
        if not username:
            username = f'{addr[0]}:{addr[1]}'

        # --- Put client into default group 'general' ---
        current_group = 'general'
        with groups_lock:
            groups.setdefault(current_group, set()).add((conn, username))

        welcome = f'[{current_group}] {username} joined the chat.\n'
        broadcast(current_group, welcome, exclude_conn=None)

        conn.sendall(
            f'You are in group "{current_group}". '
            f'Use /join <group_name> to switch groups, /quit to leave.\n'.encode('utf-8')
        )

        # --- Main receive loop ---
        while True:
            data = conn.recv(1024)
            if not data:
                break  # client disconnected

            text = data.decode('utf-8').strip()
            if not text:
                continue

            # --- Commands ---
            if text.startswith('/join '):
                new_group = text.split(maxsplit=1)[1].strip()
                if not new_group:
                    conn.sendall(b'Usage: /join <group_name>\n')
                    continue

                # move client to new group
                with groups_lock:
                    # remove from old group
                    groups[current_group].discard((conn, username))
                    if not groups[current_group]:
                        groups.pop(current_group, None)

                    current_group = new_group
                    groups.setdefault(current_group, set()).add((conn, username))

                conn.sendall(
                    f'You joined group "{current_group}".\n'.encode('utf-8')
                )
                broadcast(
                    current_group,
                    f'[{current_group}] {username} joined this group.\n',
                    exclude_conn=conn,
                )

            elif text == '/quit':
                conn.sendall(b'Goodbye!\n')
                break

            else:
                # regular chat message
                msg = f'[{current_group}] {username}: {text}\n'
                broadcast(current_group, msg, exclude_conn=None)

    except ConnectionResetError:
        # client crashed / killed
        pass
    finally:
        # clean up from any group when client disconnects
        with groups_lock:
            for group, members in list(groups.items()):
                to_remove = [(c, u) for (c, u) in members if c is conn]
                for item in to_remove:
                    members.discard(item)
                if not members:
                    groups.pop(group, None)
        conn.close()


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # allow quick restart on same port
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f'Server listening on {HOST}:{PORT}')

        while True:
            conn, addr = s.accept()
            print('Connected by', addr)
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()


if __name__ == '__main__':
    main()
