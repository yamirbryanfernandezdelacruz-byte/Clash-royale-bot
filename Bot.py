
import time

print("================================")
print("   CLASH ROYALE - BOT ASSISTANT")
print("================================")

elixir_rival = 5.0
ultimo_tiempo = time.time()

print("\nAsistente iniciado correctamente.")
print("Escribe el coste de elixir de la carta")
print("que acaba de jugar tu rival.")
print("Escribe 'salir' para terminar.\n")

while True:
    entrada = input("Coste de carta rival: ")

    if entrada.lower() == "salir":
        print("Asistente apagado.")
        break

    try:
        coste = float(entrada)

        if coste < 1 or coste > 10:
            print("Coste no válido.")
            continue

        ahora = time.time()
        segundos = ahora - ultimo_tiempo

        elixir_rival = min(
            10,
            elixir_rival + segundos / 2.8
        )

        elixir_rival = max(0, elixir_rival - coste)
        ultimo_tiempo = ahora

        print("----------------------------")
        print("Elixir rival estimado:",
              round(elixir_rival, 1))
        print("----------------------------")

    except ValueError:
        print("Introduce un número válido.")
