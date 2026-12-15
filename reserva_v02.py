nombre = input("¿Cual es su nombre?")
actividad = input("¿Que actividad quiere reservar?")
fecha = input("¿Para que fecha quiere hacer la reserva?")
plazas_txt = input("¿Cuántas plazas quieres reservar?")

plazas = int(plazas_txt)
tarifa_demo = 12.5
total_estimado = plazas * tarifa_demo



print("\n---    Solicitud de reservas recibida    ---")
print("Su nombre es:", nombre)
print("La actividad seleccionada es: ", actividad)
print("La fecha asignada es:", fecha)
print("Plazas reservadas:", plazas)
print("Precio por entrada:", tarifa_demo)
print("Total a abonar:", total_estimado)