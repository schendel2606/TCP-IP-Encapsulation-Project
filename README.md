# TCP/IP Encapsulation & Chat System Project 📡

## Overview
This project consists of two main parts as required by the Computer Networking course curriculum:
1. **Packet Encapsulation**: Simulating the TCP/IP stack by transforming CSV application messages into network packets using Scapy.
2. **Multi-Client Chat Application**: A robust, multithreaded TCP server/client system using Python Sockets.

## Project Contents
### Part 1: Encapsulation
* **Network_Project.ipynb**: Jupyter Notebook with code, execution outputs, and analysis.
* **group01_http_input.csv**: Input file with application-layer messages.
* **final_capture_filtered.pcapng**: Wireshark capture of the encapsulated traffic.

### Part 2: Chat System
* **server.py**: Multithreaded TCP server handling 5+ concurrent clients.
* **client.py**: Chat client for real-time messaging.
* **chat_capture.pcapng**: Wireshark capture showing handshake, data exchange, and termination.
* **Evidence Images**: Screenshots illustrating TCP/IP layer analysis.

## Technologies Used
* **Python 3.x** (Internal modules: `socket`, `threading`, `struct`)
* **Scapy** (Packet crafting)
* **Pandas** (CSV handling)
* **Wireshark** (Traffic analysis)

## How to Run
### 1. Encapsulation Simulation
1. Install dependencies: `pip install scapy pandas`.
2. Ensure **Npcap** is installed on Windows.
3. Run `Network_Project.ipynb` as Administrator.

### 2. Chat System
1. Run the server: `python server.py`.
2. Open multiple terminals and run the client: `python client.py`.
3. Enter a username and use the format `TargetName:Message` to chat.