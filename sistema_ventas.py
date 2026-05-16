def procesar_pago(monto):
    print("=== PASARELA DE PAGO ===")
    print(f"[INFO] Procesando: S/. {monto}")
    # TODO: Falta validar si el monto es negativo o cero
    print("[OK] Transacción registrada con éxito.")
    return True

procesar_pago(150.50)