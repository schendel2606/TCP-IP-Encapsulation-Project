# TCP/IP Encapsulation Project 📡

## Overview
This project simulates the encapsulation process of the TCP/IP stack using Python.
It takes application messages from a CSV file, constructs valid TCP/IPv4 packets, and injects them into the network interface using Scapy.

## Project Contents
* **Network_Project.ipynb**: The main Jupyter Notebook containing the Python code and analysis report.
* **group01_http_input.csv**: The input file containing the application messages to be sent.
* **final_capture.pcapng**: A Wireshark capture file proving the packets were successfully transmitted.
* **Evidence Images**: Screenshots used in the report analysis.

## Technologies Used
* Python 3
* Scapy (Packet crafting & injection)
* Pandas (Data handling)
* Wireshark (Traffic analysis)
* Npcap Loopback Adapter (Windows Layer 2 injection)

## How to Run
1. Install dependencies: `pip install scapy pandas`
2. Ensure Npcap is installed with "WinPcap API-compatible mode".
3. Run the notebook as Administrator.
