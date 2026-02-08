def parity(data, type='even'):
    binary_str = ''.join(format(ord(c), '08b') for c in data)
    ones = binary_str.count('1')
    
    if type == 'even':
        return "0" if ones % 2 == 0 else "1"
    else: # odd
        return "1" if ones % 2 == 0 else "0"

def matrix_parity(data):
    satir_parity = ""
    binary_satirlar = []

    for char in data:
        binary_deger = format(ord(char), '08b')
        binary_satirlar.append(binary_deger)

        satir_p = "0" if binary_deger.count('1') % 2 == 0 else "1"
        satir_parity += satir_p

    sutun_parity_byte = ""
    for sutun_index in range(8): 
        sutun_toplam = 0
        for binary_satir in binary_satirlar:
            if binary_satir[sutun_index] == '1':
                sutun_toplam += 1
        
        sutun_parity_byte += "0" if sutun_toplam % 2 == 0 else "1"
        
    return f"{satir_parity}-{sutun_parity_byte}"

def crc_16(data):
    polynomial = 0x8005
    crc = 0x0000
    
    for byte in data.encode('utf-8'):
        crc ^= (byte << 8)
        for _ in range(8):
            if (crc & 0x8000):
                crc = (crc << 1) ^ polynomial
            else:
                crc = crc << 1
            crc &= 0xFFFF # 16 bit sınırla
            
    return f"{crc:04X}"

def hamming(data):
    hamming_kod = ""
    for char in data:
        deger = ord(char)
        upper = deger // 16       
        lower = deger % 16    
        
        for nibble in [upper, lower]:
            d1 = (nibble // 1) % 2
            d2 = (nibble // 2) % 2
            d3 = (nibble // 4) % 2
            d4 = (nibble // 8) % 2

            p1 = (d1 + d2 + d4) % 2
            p2 = (d1 + d3 + d4) % 2
            p4 = (d2 + d3 + d4) % 2

            hamming_bits = [p1, p2, d1, p4, d2, d3, d4]

            h_deger = 0
            for i in range(7):
                h_deger = h_deger * 2 + hamming_bits[i]

            hamming_kod += f"{h_deger:X}"
    
    return hamming_kod

def checksum(data):
    byte_data = data.encode('utf-8')
    if len(byte_data) % 2 == 1:
        byte_data += b'\0'
    
    total_sum = 0
    
    for i in range(0, len(byte_data), 2):
        word = byte_data[i] * 256 + byte_data[i+1]
        total_sum += word
        
        while total_sum > 65535:
            total_sum = (total_sum - 65536) + 1
    
    checksum = 65535 - total_sum
    return f"{checksum:04X}"