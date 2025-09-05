# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 19:50:28 2025

@author: loann
"""
import pickle

def send_msg(conn, obj):
    data   = pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL)
    length = len(data).to_bytes(4, "big")
    conn.sendall(length + data)

def recvall(conn, n):
    buf = b""
    while len(buf) < n:
        chunk = conn.recv(n - len(buf))
        if not chunk:
            return None
        buf += chunk
    return buf

def recv_msg(conn):
    raw_len = conn.recv(4)
    if not raw_len:
        return None
    msg_len = int.from_bytes(raw_len, "big")
    buf = b""
    while len(buf) < msg_len:
        chunk = conn.recv(msg_len - len(buf))
        if not chunk:
            return None
        buf += chunk
    return pickle.loads(buf)
