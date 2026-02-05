    #1. Definir valor actual de los cambios
cambio_eur_a_mex = 23.70
cambio_usd_a_mex = 20.75

    #2. Pedir al usuario el tipo de conversion (euro-mx) (usd-mx)
tipo_conversion = input("Ingrese la moneda origen a convertir para MEX (EUR/USD): ").upper()


    #3. Pedir al usuario el monto a convertir 
monto = float(input("Ingrese el monto a convertir: "))

    #4. Realizar la conversion usando el tipo de cambio correspondiente

if tipo_conversion == "EUR":
    resultado = monto * cambio_eur_a_mex

        #5. Mostrar el resultado de la conversión
    print(f'El resultado de la conversion de EUR a MEX es: {resultado}')

if tipo_conversion == "USD":
    resultado = monto * cambio_usd_a_mex

        #5. Mostrar el resultado de la conversión
    print(f'El resultado de la conversion de DOL a MEX es: {resultado}')

else:
    print("Conversion no disponible")
