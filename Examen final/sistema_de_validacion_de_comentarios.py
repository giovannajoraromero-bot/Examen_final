comentario=input("Ingrese un comentario sobre el producto: ").strip().lower()
if "malo" in comentario:
    print("Tu cpomentario no cumple con las normas, intente de nuevo")
else:
    print("Comentario publicado con éxito")