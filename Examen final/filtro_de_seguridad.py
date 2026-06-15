c="12345"
while c==c:
    C=input("Ingrese la contraseña: ").strip().lower()
    if C==c:
        print("Contraseña insegura, ingresa  otra vez")
    else:
        C!=c
        print("Acceso concedido")
        break