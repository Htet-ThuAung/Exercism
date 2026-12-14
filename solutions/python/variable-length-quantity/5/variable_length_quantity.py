"""Variable length quality encoding and decoding"""
def encode(numbers):
    """
    encode integer to bytes
    """
    bit_length = 7
    encoded_bytes = []
    
    for number in numbers:
        groups = []
        bit_num = format(number, "b")
        end = len(bit_num)
    
        while end > 0:
            start = max(0, end- bit_length)
            result = bit_num[start:end]
    
            if len(result) < bit_length:
                result = result.rjust(bit_length, "0")
            groups.append(result)
            end = start
    
        groups = groups[::-1]
    
        for bit_index,bit_string in enumerate(groups):
            if bit_index == len(groups) -1:
                encode_bit_string = "0" + bit_string
            else:
                encode_bit_string = "1" + bit_string
            encoded_bytes.append(int(encode_bit_string, 2))

    return encoded_bytes


def decode(bytes_):
    """
    decode back byte string to integers
    """
    current_bits = ""
    decoded_ints = []

    for b in bytes_:
        binary = format(b, "08b")
        
        continuation_bit, data_bits = binary[0], binary[1:]

        current_bits += data_bits

        if continuation_bit == "0":
            decoded_ints.append(int(current_bits, 2))

            current_bits = ""
            
    if current_bits != "":
        raise ValueError("incomplete sequence")

    return decoded_ints