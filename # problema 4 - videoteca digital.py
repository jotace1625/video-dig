# problema 4 - videoteca digital

# matriz con informacion de los titulos
# [Titulo, año, calificaciones, genero]

videoteca = [
    ["interestelar", 2014, 9.0, "ciencia ficcion"],
    ["avatar", 2009, 8.2, "Accion" ],
    ["Oppenheimer", 2023, 9.1, "Drama"],
    ["Mario bros", 2023, 7.8, "Animacion"],
    ["Avenger Endgame", 2019, 8.5, "Accion"],
    ["Duna", 2021, 8.7, "Ciencia ficcion"],
    ["Spider-Man No Way Home", 2021, 8.4, "Accion"]
]
# Funcion para contar titulos

def contar_titulos(lista,calificacion_minima,anio_limite):

    contador = 0

    for titulo in lista:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        # condiciones solicitadas
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            
    return contador

# valor limites

calificacion_requerida = 8.5
anio_requerido = 2020

# Lamado de la funcion
resultado = contar_titulos(
    videoteca,
    calificacion_requerida,
    anio_requerido
)

#salida final

print("Cantidad de titulos populares y recientes:", resultado)