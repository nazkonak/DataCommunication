import socket
from common import *

HOST = '127.0.0.1'
PORT = 65433

def start_receiver():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"CLIENT 2 Dinliyor: {PORT}")
        
        while True: 
            conn, addr = s.accept()
            with conn:
                data = conn.recv(4096).decode('utf-8')
                if not data: break
                
                try:
                    parts = data.split('|')
                    incoming_text = parts[0]
                    method = parts[1]
                    incoming_control = parts[2]
                    
                    print(f"\nYENİ PAKET GELDİ")
                    print(f"Received Data: {incoming_text}")
                    print(f"Method       : {method}")
                    print(f"Sent Check Bits  : {incoming_control}")

                    computed_control = ""
                    
                    if method == "PARITY":
                        computed_control = parity(incoming_text)
                    elif method == "2DPARITY":
                        computed_control = matrix_parity(incoming_text)
                    elif method == "CRC":
                        computed_control = crc_16(incoming_text)
                    elif method == "HAMMING":
                        computed_control = hamming(incoming_text)
                    elif method == "CHECKSUM":
                        computed_control = checksum(incoming_text)
                    
                    print(f"Computed Check Bits: {computed_control}")

                    if incoming_control == computed_control:
                        print("Status: DATA CORRECT")
                    else:
                        print("Status: DATA CORRUPTED")
                        
                except Exception as e:
                    print(f"Paket işleme hatası: {e}")

if __name__ == "__main__":
    start_receiver()