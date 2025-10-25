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
    tcomp = ""
    for bit in binary:
        tcomp += str(int(bit) ^ 1)
    tcomp = binary_add(tcomp, "001")
    return tcomp


def binary_add(val1, val2):
    if len(val1) > len(val2):
        len_diff = len(val1) - len(val2)
        val2 = str(val2[0] * len_diff) + val2
    else:
        len_diff = len(val2) - len(val1)
        val1 = str(val1[0] * len_diff) + val1

    carry = 0
    res = ""
    for i in range(len(val1) - 1, -1, -1):
        bit1 = int(val1[i])
        bit2 = int(val2[i])

        summ = carry + bit1 + bit2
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

    if carry != 0 and len(res) < len(val1):
        res = str(carry) + res

    return res


def convert_octal_to_bin(val):
    neg = False
    full_num = val
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]

    binary = ""
    for digit in full_num:
        binary_one = ""
        digit_int = int(digit)
        for num in range(0, 3):
            if math.floor(digit_int) > 0:
                binary_one = str(int(digit_int % 2)) + binary_one
                digit_int /= 2
            else:
                binary_one = "0" + binary_one
        binary += binary_one

    tcomp = ""
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary

    return [binary, tcomp]


def convert_hexadecimal_to_bin(val):
    neg = False
    full_num = val
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]

    binary = ""
    for digit in full_num:
        binary_one = ""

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

        for num in range(0, 4):
            if math.floor(digit_int) > 0:
                binary_one = str(int(digit_int % 2)) + binary_one
                digit_int /= 2
            else:
                binary_one = "0" + binary_one
        binary += binary_one

    tcomp = ""
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary

    return [binary, tcomp]


def convert_decimal_to_bin(val):
    neg = False
    full_num = val
    if val[0] == '-' or val[0] == '+':
        if val[0] == '-':
            neg = True
        full_num = val[1:]

    val_int = int(full_num)

    bits = [1]
    max_bit = 1

    while True:
        max_bit *= 2
        if max_bit > val_int:
            break
        bits.append(max_bit)

    binary = ""
    approx_val = 0
    for i in range(len(bits) - 1, -1, -1):
        bit = bits[i]
        if approx_val + bit <= val_int:
            # print(bit, ": 1")
            binary += "1"
            approx_val += bit
        else:
            # print(bit, ": 0")
            binary += "0"

    tcomp = ""
    if neg:
        tcomp = "11" + twos_complement(binary)
    else:
        binary = "00" + binary

    return [binary, tcomp]


def convert_val_to_bin(val, base):
    if base == 'o':
        return convert_octal_to_bin(val)
    if base == 'd':
        return convert_decimal_to_bin(val)
    if base == 'h':
        return convert_hexadecimal_to_bin(val)


def convert_bin_to_octal(binary):
    # Pad binary to make length multiple of 3
    while len(binary) % 3 != 0:
        binary = '0' + binary
    # Convert each group of 3 bits to octal digit
    octal = ""
    for i in range(0, len(binary), 3):
        group = binary[i:i+3]
        octal_digit = int(group[0]) * 4 + int(group[1]) * 2 + int(group[2])
        octal += str(octal_digit)
    # Remove leading zeros
    octal = octal.lstrip('0') or '0'
    return octal


def convert_bin_to_hexadecimal(binary):
    # Pad binary to make length multiple of 4
    while len(binary) % 4 != 0:
        binary = '0' + binary
    # Convert each group of 4 bits to hex digit
    hex_digits = "0123456789ABCDEF"
    hexadecimal = ""
    for i in range(0, len(binary), 4):
        group = binary[i:i+4]
        hex_value = int(group[0]) * 8 + int(group[1]) * 4 + int(group[2]) * 2 + int(group[3])
        hexadecimal += hex_digits[hex_value]
    # Remove leading zeros
    hexadecimal = hexadecimal.lstrip('0') or '0'
    return hexadecimal


def convert_bin_to_decimal(binary):
    # Convert binary to decimal
    decimal = 0
    power = 0
    for i in range(len(binary) - 1, -1, -1):
        if binary[i] == '1':
            decimal += 2 ** power
        power += 1
    return str(decimal)


def convert_bin_to_val(val, base):
    neg = False
    if val[0] == "1":
        val = twos_complement(val)
        neg = True

    final = ""
    if base == 'o':
        final = convert_bin_to_octal(val)
    if base == 'd':
        final = convert_bin_to_decimal(val)
    if base == 'h':
        final = convert_bin_to_hexadecimal(val)
    if base == 'b':
        final = val

    if neg:
        final = "-" + final
    return final


print("Binary arithmetics simulator using string operations")
print("Syntax: val base val base = res_base")
print("val = [0-F]+")
print("base = [o, h, d]")
print("res_base = [o, h, d, b]")
print("Example: -10 d +20 o = d")
print("")
while True:
    inp = input("Input>>")

    slices = inp.split()

    val1 = slices[0]
    base1 = slices[1]
    res1 = convert_val_to_bin(val1, base1)
    bin1 = res1[0]
    if res1[1] != "":
        bin1 = res1[1]

    val2 = slices[2]
    base2 = slices[3]
    res2 = convert_val_to_bin(val2, base2)
    bin2 = res2[0]
    if res2[1] != "":
        bin2 = res2[1]
    # print(bin1 + "+" + bin2)

    final = binary_add(bin1, bin2)
    final_val = convert_bin_to_val(final, slices[5])
    print("Res: " + final_val)
