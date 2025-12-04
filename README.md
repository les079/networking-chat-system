# COSC 2327 – Networking Chat System (Option 1B)

## Student Name
Lucy Steed

## Project Option
Option 1B – LLM-Assisted Networked Chat Application

---

## Project Description

This project is a Python-based client-server chat application that allows multiple users to communicate in real time through a central server. The server supports multiple simultaneous clients and multiple independent chat groups. Users can switch between chat groups using text commands.

This project was designed using Python socket programming and multithreading. A Large Language Model (ChatGPT) was used for assistance with debugging, system structure, and user experience improvements.

---

## Features

- Multiple clients can connect at the same time
- Server handles each client on a separate thread
- Users can join different chat groups using `/join <group>`
- Messages only appear within the sender’s group
- Clients can disconnect using `/quit`
- Username prompt is clearly displayed at login

---

## File List

- `server.py` – Main server program
- `client.py` – Client program
- `README.md` – Instructions and project overview

---

## How to Run the Project

### 1. Open the Project Folder in VS Code

Make sure `server.py` and `client.py` are in the same folder.

---

### 2. Start the Server (Terminal 1)


You should see:

Server listening on 127.0.0.1:5000


Leave this terminal running.

---

### 3. Start Clients (Terminal 2, 3, etc.)

In a new terminal window for each user run:

python3 client.py


You will be prompted to enter a username.

---

### 4. Chat Commands

| Command | Description |
|--------|-------------|
| `/join groupname` | Join or create a chat group |
| `/quit` | Disconnect from the server |
| Any other text | Sends a message to your current group |

---

## Demonstration Overview

The demonstration shows:
- Multiple clients connecting at the same time
- Messages being sent through the server
- Group isolation using the `/join` command
- Clean client disconnection using `/quit`

---

## LLM Usage Disclosure

ChatGPT (GPT-5.1) was used to assist with:
- Designing the client-server structure
- Implementing threading and group management
- Debugging socket timing issues
- Improving user prompts and usability

All code was written, tested, and executed locally by the student.

---

## Technologies Used

- Python 3
- VS Code
- Socket Programming
- Multithreading
# networking-chat-system
