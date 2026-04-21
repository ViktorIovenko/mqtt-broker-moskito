# Moskito — MQTT Broker Utilities

A set of Python utilities for working with MQTT protocol at a low level, including a custom broker relay, WebSocket client, and manual packet construction.

## Features

- **`main.py`** — Manually constructs MQTT CONNECT packets at the byte level (raw TCP sockets), without any MQTT library
- **`broker.py`** — Async WebSocket relay that connects to an upstream MQTT broker
- **`client.py`** — TCP client that sends formatted messages to the broker
- **`websocet.py`** — Async WebSocket listener for receiving broker messages

## Why this project?

This project demonstrates understanding of the **MQTT protocol internals** — building packets manually byte-by-byte instead of relying on a library. Useful for IoT, embedded systems, and network protocol learning.

## Stack

- Python 3 / `asyncio`
- `websockets`
- Raw TCP sockets (no MQTT library)

## Setup

```bash
pip install websockets
```

Set your VPS/broker IP in each file (replace `YOUR_VPS_IP`):

```python
broker = "YOUR_VPS_IP"
```

## Usage

```bash
# Connect to MQTT broker manually
python main.py

# Listen via WebSocket
python broker.py

# Send test messages
python client.py
```
