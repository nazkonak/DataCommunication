import socket
import random
import string

HOST_LISTEN = '127.0.0.1' # Client 1'i buradan dinleyecek
PORT_LISTEN = 65432       
HOST_SEND = '127.0.0.1'   # Client 2'ye buraya gönderecek
PORT_SEND = 65433         

def corrupt_data(text):
    secim = random.randint(1, 7)
    
    if secim == 1:  # Bit Flip
        char_list = list(text)
        index = random.randint(0, len(text) - 1)
        ascii_deger = ord(char_list[index])
        bit_index = random.randint(0, 7)
        bit_value = 2 ** bit_index 

        if (ascii_deger // bit_value) % 2 == 0:
            ascii_deger += bit_value   # bit 0 → 1
        else:
            ascii_deger -= bit_value   # bit 1 → 0

        char_list[index] = chr(ascii_deger)

        print(f"[SERVER] Bit Flip ('{text[index]}' -> '{char_list[index]}')")
        return "".join(char_list)

    elif secim == 2: # karakter değiştirme
        char_list = list(text)
        index = random.randint(0, len(text)-1)
        eski = char_list[index]
        char_list[index] = 'X' # Rastgele 'X' koyduk
        print(f"[SERVER] Substitution ('{eski}' -> 'X')")
        return "".join(char_list)
        
    elif secim == 3: # karakter silme
        index = random.randint(0, len(text)-1)
        deleted = text[index]
        print(f"[SERVER] Deletion ('{deleted}' silindi)")
        return text[:index] + text[index+1:]
    
    elif secim == 4: # karakter ekleme
        random_karakter = random.choice(string.ascii_letters)
        index = len(text) // 2
        yeni_text = text[:index] + random_karakter + text[index:]
        print(f"[SERVER] Random Character Insertion ('{text}' -> '{yeni_text}')")
        return yeni_text
    
    elif secim == 5: # karakterleri yer değiştirme
        index = random.randint(0, len(text)-2)
        char_list = list(text)

        temp = char_list[index]
        char_list[index] = char_list[index+1]
        char_list[index+1] = temp

        yeni_text = "".join(char_list)
        print(f"[SERVER] Character Swapping ('{text}' -> '{yeni_text}')")
        return yeni_text
    
    elif secim == 6: # birden fazla bite bit flip
        char_list = list(text)
        toplam_bit = len(text) * 8
        flip = random.randint(1, toplam_bit)

        for i in range(flip):
            karakter_index = random.randint(0, (len(char_list)-1))
            ascii_deger = ord(char_list[karakter_index])

            bit_index = random.randint(0,7)
            bit_deger = 2 ** bit_index

            if (ascii_deger // bit_deger) % 2 == 0:
                ascii_deger += bit_deger
            else:
                ascii_deger -= bit_deger

            char_list[karakter_index] = chr[ascii_deger]

            yeni_text = "".join(char_list)
            print(f"[SERVER] Multiple Bit Flips ('{text}' -> '{yeni_text}', flip={flip})")
            return yeni_text
    elif secim == 7: # burst error
        if len(text) < 3:
            print("[SERVER] Text kisa")
            return text
        
        char_list = list(text)
        burst_length = random.randint(3, min(8, len(text)))
        start_index = random.randint(0, len(text) - burst_length)

        for i in range(start_index, start_index + burst_length):
            ascii_deger = ord(char_list[i])

            bit_index = random.randint(0, 7)
            bit_value = 2 ** bit_index

            if (ascii_deger // bit_value) % 2 == 0:
                ascii_deger += bit_value  
            else:
                ascii_deger -= bit_value  

            char_list[i] = chr(ascii_deger)

        yeni_text = "".join(char_list)
        print(f"[SERVER] Burst Error ('{text}' -> '{yeni_text}', start_index={start_index}, length={burst_length})")
        return yeni_text

    return text

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_listen:
        s_listen.bind((HOST_LISTEN, PORT_LISTEN))
        s_listen.listen()
        print(f"SERVER BAŞLATILDI")
        print(f"Dinleniyor: {HOST_LISTEN}:{PORT_LISTEN}")
        print("Client 1'den veri bekleniyor...")
        
        while True: 
            try:
                conn, addr = s_listen.accept()
                with conn:
                    print(f"\n[BAĞLANTI] Client 1 bağlandı: {addr}")
                    packet = conn.recv(1024).decode('utf-8')
                    
                    if not packet: continue
                    
                    print(f"[GELEN] Paket: {packet}")
                    
                    try:
                        parts = packet.split('|')

                        data = parts[0]
                        method = parts[1]
                        checksum = parts[2]

                        corrupted_data = corrupt_data(data)
                        new_packet = f"{corrupted_data}|{method}|{checksum}"

                        try:
                            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s_send:
                                s_send.connect((HOST_SEND, PORT_SEND))
                                s_send.sendall(new_packet.encode('utf-8'))
                                print(f"[İLETİLDİ] Client 2'ye gönderildi: {new_packet}")
                        except ConnectionRefusedError:
                            print("Client 2 açık değil")
                            
                    except ValueError:
                        print("Paket formatı bozuk işlenemedi.")
                        
            except KeyboardInterrupt:
                print("\nServer kapatılıyor...")
                break

if __name__ == "__main__":
    start_server()