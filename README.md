# Burrows-Wheeler Transform (BWT) Client-Server Implementation

This repository contains a Python implementation of the Burrows-Wheeler Transform algorithm utilizing a TCP/IP client-server architecture.

## Overview

The system consists of three primary components:

* **bwt.py**: The core library containing the `bwt` function which implements the transformation logic.
* **server.py**: A TCP server that accepts string data, processes it via the BWT algorithm, and returns the result to the sender.
* **client.py**: A command-line utility that allows users to input strings and receive the transformed "echo" from the server.

## Technical Specifications

### Algorithm Logic

The `bwt` function performs the following operations:

1. Converts the input string to uppercase for consistency.
2. Wraps the string with start (`^`) and end (`$`) markers.
3. Generates a table of all possible cyclic rotations of the string.
4. Sorts the table lexicographically.
5. Constructs the result by concatenating the last character of each sorted row.

### Network Configuration

* **Host**: 127.0.0.1 (localhost)
* **Port**: 5000
* **Protocol**: TCP (SOCK_STREAM)
* **Buffer Size**: 1024 bytes

## Execution Instructions

### 1. Start the Server

Open a terminal and execute the server script. It will listen for a single connection:

```bash
python server.py

```

### 2. Run the Client

In a separate terminal, execute the client script and enter the string you wish to transform:

```bash
python client.py

```

### 3. Standalone Usage

You can test the transformation logic independently by running the BWT script directly:

```bash
python bwt.py

```

## Dependencies

* Python 3.x
* Standard `socket` library

---
