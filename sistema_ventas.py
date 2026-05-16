def procesar_pago(monto):
    print("=== PASARELA DE PAGO ===")
    print(f"[INFO] Procesando: S/. {monto}")

    # BUG SOLUCIONADO: Validación añadida en la rama de release
    if monto <= 0:
        print("[ERROR] El monto de la transacción debe ser mayor a cero.")
        return False

    print("[OK] Transacción registrada con éxito.")
    return True

procesar_pago(150.50)

