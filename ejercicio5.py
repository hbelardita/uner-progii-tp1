def clave_valida(clave: str) -> bool:
    LONGITUD_MINIMA = 6
    LONGITUD_MAXIMA = 20
    cumple_longitud = LONGITUD_MINIMA <= len(clave) <= LONGITUD_MAXIMA
    tiene_numero = any(caracter.isdigit() for caracter in clave)
    tiene_espacio = " " in clave
    return cumple_longitud and tiene_numero and not tiene_espacio


print(clave_valida("abc123"))
print(clave_valida("abcd"))
print(clave_valida("abcdef ghi123"))
print(clave_valida("password123"))
