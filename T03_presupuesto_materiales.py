unidades_txt = input("Número de unidades: ")
precio_txt = input("Precio por unidad (usa punto decimal): ")
envio_txt = input("Coste de envío de ejemplo: ")

unidades = int(unidades_txt)
precio = float(precio_txt)
envio = float(envio_txt)

subtotal = unidades * precio
total = subtotal + envio

print("Unidades:", unidades)
print("Subtotal:", subtotal)
print("Envío:", envio)
print("Total:", total)
