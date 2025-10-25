# Program berikut ini menggunakan sintaks berikut:
# <nilai1> <basis1> <nilai2> <basis2> = <basis_hasil>
#
# Yang mana nilai dapat berupa angka dari 0 hingga F,
# baik itu dalam bentuk desimal, oktal, ataupun heksadesimal.
# Nilai juga dapat didahului oleh tanda minus ataupun plus.
# Sehingga, tanda operasi aritmatik (baik plus ataupun minus) tidak
# diperlukan. Kedua nilai di atas akan selalu ditambahkan oleh program.
# Jika pengguna ingin mengurangi dua angka, maka gunakanlah minus
# untuk angka di belakang. Contoh 1 d -2 d, yang artinya,
# 1 desimal + (-2 desimal) atau bisa juga dianggap 1 desimal - 2 desimal.
#
# Lalu basis dapat berupa tanda 'd' untuk desimal, 'o' untuk oktal,
# atau 'h' untuk heksadesimal.
#
# Contoh input:
# -10 d +2 o = d
#   Yang berarti: minus sepuluh dalam basis desimal, ditambah dua dalam
#   basis oktal, dan hasil yang diharapkan adalah dalam bentuk desimal.
#
# Available under the MIT License.
# Author: Hoshizora Chi

import math


def twos_complement(binary):
    """
    Menghitung two's complement dari bilangan biner.
    Two's complement digunakan untuk merepresentasikan bilangan negatif dalam biner.
    
    Args:
        binary: String bilangan biner
        
    Returns:
        String bilangan biner hasil two's complement
    """
    # Flip semua bit (0 menjadi 1, 1 menjadi 0)
    tcomp = ""
    for bit in binary:
        tcomp += str(int(bit) ^ 1)
    
    # Tambahkan 1 ke hasil flip
    tcomp = binary_add(tcomp, "001")
    return tcomp


def binary_add(val1, val2):
    """
    Menambahkan dua bilangan biner dalam bentuk string.
    
    Args:
        val1: String bilangan biner pertama
        val2: String bilangan biner kedua
        
    Returns:
        String hasil penjumlahan dalam bentuk biner
    """
    # Samakan panjang kedua bilangan dengan sign extension
    # (mengulang bit paling kiri untuk menjaga tanda)
    if len(val1) > len(val2):
        len_diff = len(val1) - len(val2)
        val2 = str(val2[0] * len_diff) + val2
    else:
        len_diff = len(val2) - len(val1)
        val1 = str(val1[0] * len_diff) + val1

    carry = 0  # Menyimpan nilai carry untuk penjumlahan
    res = ""   # Menyimpan hasil penjumlahan
    
    # Loop dari bit paling kanan (LSB) ke kiri (MSB)
    for i in range(len(val1) - 1, -1, -1):
        bit1 = int(val1[i])
        bit2 = int(val2[i])

        # Jumlahkan bit1, bit2, dan carry
        summ = carry + bit1 + bit2
        
        # Tentukan hasil bit dan carry berdasarkan jumlah
        if summ == 0:
            res = "0" + res
            carry = 0
        elif summ == 1:
            res = "1" + res
            carry = 0
        elif summ == 2:
            res = "0" + res
            carry = 1
        elif summ == 3:
            res = "1" + res
            carry = 1

    # Tambahkan carry di depan jika masih ada
    if carry != 0 and len(res) < len(val1):
        res = str(carry) + res

    return res


def convert_octal_to_bin(val):
    """
    Mengkonversi bilangan oktal ke biner.
    
    Args:
        val: String bilangan oktal (dapat dimulai dengan +/-)
        
    Returns:
        List berisi [binary_positif, binary_negatif]
        Jika positif, binary_negatif adalah string kosong
        Jika negatif, binary_positif adalah string kosong
    """
    neg = False
    full_num = val
    
    # Cek apakah bilangan negatif atau positif
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]  # Ambil angka tanpa tanda

    binary = ""
    # Konversi setiap digit oktal menjadi 3 bit biner
    for digit in full_num:
        binary_one = ""
        digit_int = int(digit)
        
        # Konversi satu digit oktal ke 3 bit biner
        for num in range(0, 3):
            if math.floor(digit_int) > 0:
                binary_one = str(int(digit_int % 2)) + binary_one
                digit_int /= 2
            else:
                binary_one = "0" + binary_one
        binary += binary_one

    tcomp = ""
    # Tambahkan prefix dan hitung two's complement jika negatif
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary  # Prefix 00 untuk bilangan positif

    return [binary, tcomp]


def convert_hexadecimal_to_bin(val):
    """
    Mengkonversi bilangan heksadesimal ke biner.
    
    Args:
        val: String bilangan heksadesimal (dapat dimulai dengan +/-)
        
    Returns:
        List berisi [binary_positif, binary_negatif]
        Jika positif, binary_negatif adalah string kosong
        Jika negatif, binary_positif adalah string kosong
    """
    neg = False
    full_num = val
    
    # Cek apakah bilangan negatif atau positif
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]  # Ambil angka tanpa tanda

    binary = ""
    # Konversi setiap digit heksadesimal menjadi 4 bit biner
    for digit in full_num:
        binary_one = ""

        # Konversi huruf A-F ke nilai desimal 10-15
        if digit == "A" or digit == "a":
            digit_int = 10
        elif digit == "B" or digit == "b":
            digit_int = 11
        elif digit == "C" or digit == "c":
            digit_int = 12
        elif digit == "D" or digit == "d":
            digit_int = 13
        elif digit == "E" or digit == "e":
            digit_int = 14
        elif digit == "F" or digit == "f":
            digit_int = 15
        else:
            digit_int = int(digit)

        # Konversi satu digit heksadesimal ke 4 bit biner
        for num in range(0, 4):
            if math.floor(digit_int) > 0:
                binary_one = str(int(digit_int % 2)) + binary_one
                digit_int /= 2
            else:
                binary_one = "0" + binary_one
        binary += binary_one

    tcomp = ""
    # Tambahkan prefix dan hitung two's complement jika negatif
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary  # Prefix 00 untuk bilangan positif

    return [binary, tcomp]


def convert_decimal_to_bin(val):
    """
    Mengkonversi bilangan desimal ke biner.
    
    Args:
        val: String bilangan desimal (dapat dimulai dengan +/-)
        
    Returns:
        List berisi [binary_positif, binary_negatif]
        Jika positif, binary_negatif adalah string kosong
        Jika negatif, binary_positif adalah string kosong
    """
    neg = False
    full_num = val
    
    # Cek apakah bilangan negatif atau positif
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]  # Ambil angka tanpa tanda

    val_int = int(full_num)

    # Buat list berisi pangkat 2 (1, 2, 4, 8, 16, ...)
    bits = [1]
    max_bit = 1

    # Cari pangkat 2 terbesar yang tidak melebihi nilai
    while True:
        max_bit *= 2
        if max_bit > val_int:
            break
        bits.append(max_bit)

    # Konversi desimal ke biner dengan metode subtraksi
    binary = ""
    approx_val = 0
    for i in range(len(bits) - 1, -1, -1):
        bit = bits[i]
        if approx_val + bit <= val_int:
            # Jika bit bisa ditambahkan tanpa melebihi nilai
            binary += "1"
            approx_val += bit
        else:
            # Jika bit akan membuat nilai melebihi target
            binary += "0"

    tcomp = ""
    # Tambahkan prefix dan hitung two's complement jika negatif
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary  # Prefix 00 untuk bilangan positif

    return [binary, tcomp]


def convert_val_to_bin(val, base):
    """
    Wrapper function untuk mengkonversi nilai dengan basis tertentu ke biner.
    
    Args:
        val: String nilai yang akan dikonversi
        base: Character basis ('o' untuk oktal, 'd' untuk desimal, 'h' untuk hex)
        
    Returns:
        List berisi [binary_positif, binary_negatif]
    """
    if base == 'o':
        return convert_octal_to_bin(val)
    if base == 'd':
        return convert_decimal_to_bin(val)
    if base == 'h':
        return convert_hexadecimal_to_bin(val)


def convert_bin_to_octal(binary):
    """
    Mengkonversi bilangan biner ke oktal.
    
    Args:
        binary: String bilangan biner (tanpa prefix sign)
        
    Returns:
        String bilangan dalam basis oktal
    """
    # Padding agar panjang binary kelipatan 3
    while len(binary) % 3 != 0:
        binary = '0' + binary
    
    # Konversi setiap 3 bit menjadi 1 digit oktal
    octal = ""
    for i in range(0, len(binary), 3):
        group = binary[i:i+3]
        # Hitung nilai oktal: bit1*4 + bit2*2 + bit3*1
        octal_digit = int(group[0]) * 4 + int(group[1]) * 2 + int(group[2])
        octal += str(octal_digit)
    
    # Hapus leading zeros
    octal = octal.lstrip('0') or '0'
    return octal


def convert_bin_to_hexadecimal(binary):
    """
    Mengkonversi bilangan biner ke heksadesimal.
    
    Args:
        binary: String bilangan biner (tanpa prefix sign)
        
    Returns:
        String bilangan dalam basis heksadesimal
    """
    # Padding agar panjang binary kelipatan 4
    while len(binary) % 4 != 0:
        binary = '0' + binary
    
    # Konversi setiap 4 bit menjadi 1 digit heksadesimal
    hex_digits = "0123456789ABCDEF"
    hexadecimal = ""
    for i in range(0, len(binary), 4):
        group = binary[i:i+4]
        # Hitung nilai hex: bit1*8 + bit2*4 + bit3*2 + bit4*1
        hex_value = int(group[0]) * 8 + int(group[1]) * 4 + int(group[2]) * 2 + int(group[3])
        hexadecimal += hex_digits[hex_value]
    
    # Hapus leading zeros
    hexadecimal = hexadecimal.lstrip('0') or '0'
    return hexadecimal


def convert_bin_to_decimal(binary):
    """
    Mengkonversi bilangan biner ke desimal.
    
    Args:
        binary: String bilangan biner (tanpa prefix sign)
        
    Returns:
        String bilangan dalam basis desimal
    """
    # Konversi biner ke desimal dengan metode positional
    decimal = 0
    power = 0
    # Loop dari bit paling kanan (LSB) ke kiri (MSB)
    for i in range(len(binary) - 1, -1, -1):
        if binary[i] == '1':
            decimal += 2 ** power
        power += 1
    return str(decimal)


def convert_bin_to_val(val, base):
    """
    Mengkonversi bilangan biner ke basis yang diinginkan.
    Menangani bilangan negatif dengan two's complement.
    
    Args:
        val: String bilangan biner (dengan prefix 00 atau 11)
        base: Character basis hasil ('o', 'd', 'h', atau 'b')
        
    Returns:
        String bilangan dalam basis yang diminta (dengan tanda - jika negatif)
    """
    neg = False
    
    # Cek apakah bilangan negatif dari bit pertama
    if val[0] == "1":
        val = twos_complement(val)  # Konversi dari two's complement
        neg = True

    final = ""
    # Konversi ke basis yang diminta
    if base == 'o':
        final = convert_bin_to_octal(val)
    if base == 'd':
        final = convert_bin_to_decimal(val)
    if base == 'h':
        final = convert_bin_to_hexadecimal(val)
    if base == 'b':
        final = val

    # Tambahkan tanda minus jika bilangan negatif
    if neg:
        final = "-" + final
    return final


# Program utama
print("Binary arithmetics simulator using string operations")
print("Syntax: val base val base = res_base")
print("val = [0-F]+")
print("base = [o, h, d]")
print("res_base = [o, h, d, b]")
print("Example: -10 d +20 o = d")
print("")

while True:
    # Terima input dari pengguna
    inp = input("Input>>")

    # Pisahkan input berdasarkan spasi
    slices = inp.split()

    # Proses nilai pertama
    val1 = slices[0]
    base1 = slices[1]
    res1 = convert_val_to_bin(val1, base1)
    bin1 = res1[0]  # Ambil representasi positif
    if res1[1] != "":
        bin1 = res1[1]  # Jika negatif, gunakan two's complement

    # Proses nilai kedua
    val2 = slices[2]
    base2 = slices[3]
    res2 = convert_val_to_bin(val2, base2)
    bin2 = res2[0]  # Ambil representasi positif
    if res2[1] != "":
        bin2 = res2[1]  # Jika negatif, gunakan two's complement

    # Lakukan penjumlahan biner
    final = binary_add(bin1, bin2)
    
    # Konversi hasil ke basis yang diminta (slices[5] adalah basis hasil)
    final_val = convert_bin_to_val(final, slices[5])
    
    # Tampilkan hasil
    print("Res: " + final_val)
