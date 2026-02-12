total_libros_global = 0
total_ciencia_ficcion = 0
total_romance = 0

max_libros_autor = -1
apellido_autor_mas_productivo = ""

while True:
    apellido = input()
    if apellido.lower() == 'fin':
        break
    
    cant_libros_autor = int(input())
    total_paginas_autor = 0
    max_paginas_libro = -1
    cod_libro_mas_largo = ""
    
    for i in range(cant_libros_autor):
        codigo_libro = input()
        # Generos: 1.Ciencia Ficción, 2.Romance, 3.Acción, 4.Terror, 5.Novela, 6.Autoayuda, 7.Académico
        genero = int(input())
        paginas = int(input())
        
        total_libros_global += 1
        total_paginas_autor += paginas
        
        if genero == 1:
            total_ciencia_ficcion += 1
        elif genero == 2:
            total_romance += 1
            
        if paginas > max_paginas_libro:
            max_paginas_libro = paginas
            cod_libro_mas_largo = codigo_libro

    print(f"Autor: {apellido}")
    print(f"Total paginas: {total_paginas_autor}")
    print(f"Libro mas largo: {cod_libro_mas_largo} ({max_paginas_libro} pags)")
    
    if cant_libros_autor > max_libros_autor:
        max_libros_autor = cant_libros_autor
        apellido_autor_mas_productivo = apellido

if total_libros_global > 0:
    porc_cf = (total_ciencia_ficcion / total_libros_global) * 100
    print(f"Porcentaje Ciencia Ficcion: {porc_cf:.2f}%")
    print(f"Libros CF: {total_ciencia_ficcion} | Libros Romance: {total_romance}")
    print(f"Autor con mas libros: {apellido_autor_mas_productivo} ({max_libros_autor})")