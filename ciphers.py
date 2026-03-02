# ============================================================
#  ciphers.py — Implementasi 5 Cipher Klasik
# ============================================================

# ── HELPER ──────────────────────────────────────────────────
def clean(text):
    return ''.join(c for c in text.upper() if c.isalpha())

def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError(f"Invers modulo tidak ada untuk a={a}")


# ════════════════════════════════════════════════════════════
# 1. VIGENERE CIPHER
# ════════════════════════════════════════════════════════════
def vigenere_encrypt(text, key):
    t = clean(text)
    k = clean(key)
    if not k:
        raise ValueError("Kunci tidak boleh kosong")
    result = []
    for i, ch in enumerate(t):
        p  = ord(ch) - ord('A')
        ki = ord(k[i % len(k)]) - ord('A')
        result.append(chr((p + ki) % 26 + ord('A')))
    return ''.join(result)

def vigenere_decrypt(text, key):
    t = clean(text)
    k = clean(key)
    if not k:
        raise ValueError("Kunci tidak boleh kosong")
    result = []
    for i, ch in enumerate(t):
        c  = ord(ch) - ord('A')
        ki = ord(k[i % len(k)]) - ord('A')
        result.append(chr((c - ki) % 26 + ord('A')))
    return ''.join(result)


# ════════════════════════════════════════════════════════════
# 2. AFFINE CIPHER
# ════════════════════════════════════════════════════════════
VALID_A = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]

def affine_encrypt(text, a, b):
    if a not in VALID_A:
        raise ValueError(f"a={a} tidak valid. Gunakan: {VALID_A}")
    t = clean(text)
    return ''.join(chr((a * (ord(ch) - ord('A')) + b) % 26 + ord('A')) for ch in t)

def affine_decrypt(text, a, b):
    if a not in VALID_A:
        raise ValueError(f"a={a} tidak valid. Gunakan: {VALID_A}")
    a_inv = mod_inverse(a, 26)
    t = clean(text)
    return ''.join(chr((a_inv * (ord(ch) - ord('A') - b)) % 26 + ord('A')) for ch in t)


# ════════════════════════════════════════════════════════════
# 3. PLAYFAIR CIPHER
# ════════════════════════════════════════════════════════════
def build_playfair_matrix(key):
    k = key.upper().replace('J', 'I')
    seen = []
    for ch in k + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    return [seen[i*5:(i+1)*5] for i in range(5)]

def find_pos(matrix, ch):
    if ch == 'J':
        ch = 'I'
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c

def prepare_pairs(text):
    t = clean(text).replace('J', 'I')
    pairs = []
    i = 0
    while i < len(t):
        a = t[i]
        b = t[i+1] if i+1 < len(t) else 'X'
        if a == b:
            b = 'X'
            i += 1
        else:
            i += 2
        pairs.append((a, b))
    return pairs

def playfair_encrypt(text, key):
    if not key:
        raise ValueError("Kunci tidak boleh kosong")
    matrix = build_playfair_matrix(key)
    pairs  = prepare_pairs(text)
    result = []
    for a, b in pairs:
        ar, ac = find_pos(matrix, a)
        br, bc = find_pos(matrix, b)
        if ar == br:
            result += [matrix[ar][(ac+1)%5], matrix[br][(bc+1)%5]]
        elif ac == bc:
            result += [matrix[(ar+1)%5][ac], matrix[(br+1)%5][bc]]
        else:
            result += [matrix[ar][bc], matrix[br][ac]]
    return ''.join(result)

def playfair_decrypt(text, key):
    if not key:
        raise ValueError("Kunci tidak boleh kosong")
    matrix = build_playfair_matrix(key)
    pairs  = prepare_pairs(text)
    result = []
    for a, b in pairs:
        ar, ac = find_pos(matrix, a)
        br, bc = find_pos(matrix, b)
        if ar == br:
            result += [matrix[ar][(ac-1)%5], matrix[br][(bc-1)%5]]
        elif ac == bc:
            result += [matrix[(ar-1)%5][ac], matrix[(br-1)%5][bc]]
        else:
            result += [matrix[ar][bc], matrix[br][ac]]
    return ''.join(result)


# ════════════════════════════════════════════════════════════
# 4. HILL CIPHER
# ════════════════════════════════════════════════════════════
def det2(m):
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]

def inverse_matrix_2x2(m):
    d     = det2(m) % 26
    d_inv = mod_inverse(d, 26)
    return [
        [(d_inv *  m[1][1]) % 26, (d_inv * -m[0][1]) % 26],
        [(d_inv * -m[1][0]) % 26, (d_inv *  m[0][0]) % 26],
    ]

def hill_encrypt(text, matrix):
    t = clean(text)
    if len(t) % 2 != 0:
        t += 'X'
    result = []
    for i in range(0, len(t), 2):
        v0 = ord(t[i])   - ord('A')
        v1 = ord(t[i+1]) - ord('A')
        r0 = (matrix[0][0]*v0 + matrix[0][1]*v1) % 26
        r1 = (matrix[1][0]*v0 + matrix[1][1]*v1) % 26
        result += [chr(r0 + ord('A')), chr(r1 + ord('A'))]
    return ''.join(result)

def hill_decrypt(text, matrix):
    return hill_encrypt(text, inverse_matrix_2x2(matrix))


# ════════════════════════════════════════════════════════════
# 5. ENIGMA CIPHER
# ════════════════════════════════════════════════════════════
ROTOR_WIRINGS = [
    ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'),  # Rotor I
    ('AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'),  # Rotor II
    ('BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'),  # Rotor III
    ('ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'),  # Rotor IV
    ('VZBRGITYUPSDNHLXAWMJQOFECK', 'Z'),  # Rotor V
]
REFLECTOR = 'YRUHQSLDPXNGOKMIEBFZCWVJAT'  # UKW-B

def parse_plugboard(pb_str):
    mapping = {}
    for pair in pb_str.upper().split():
        if len(pair) == 2 and pair[0] != pair[1]:
            mapping[pair[0]] = pair[1]
            mapping[pair[1]] = pair[0]
    return mapping

def enigma_encrypt_char(ch, rotor_ids, positions, plugboard):
    ch = plugboard.get(ch, ch)
    x  = ord(ch) - ord('A')

    # Stepping
    notch0 = ROTOR_WIRINGS[rotor_ids[0]][1]
    notch1 = ROTOR_WIRINGS[rotor_ids[1]][1]
    at_n0  = chr(positions[0] + ord('A')) == notch0
    at_n1  = chr(positions[1] + ord('A')) == notch1

    if at_n1:
        positions[2] = (positions[2] + 1) % 26
        positions[1] = (positions[1] + 1) % 26
    if at_n0:
        positions[1] = (positions[1] + 1) % 26
    positions[0] = (positions[0] + 1) % 26

    # Forward
    for i in range(3):
        wiring = ROTOR_WIRINGS[rotor_ids[i]][0]
        x = (ord(wiring[(x + positions[i]) % 26]) - ord('A') - positions[i]) % 26

    # Reflector
    x = ord(REFLECTOR[x]) - ord('A')

    # Backward
    for i in range(2, -1, -1):
        wiring  = ROTOR_WIRINGS[rotor_ids[i]][0]
        shifted = (x + positions[i]) % 26
        found   = wiring.index(chr(shifted + ord('A')))
        x       = (found - positions[i]) % 26

    out = chr(x + ord('A'))
    return plugboard.get(out, out)

def enigma_process(text, rotor_ids, positions, plugboard_str):
    plugboard = parse_plugboard(plugboard_str)
    t         = clean(text)
    pos       = list(positions)
    return ''.join(enigma_encrypt_char(ch, list(rotor_ids), pos, plugboard) for ch in t)