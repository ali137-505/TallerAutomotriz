from taller import Taller

def print_vehicle(v, client_name="N/A"):
    print(f"  [{v.vehicle_id}] Placa: {v.license_plate} | {v.make} {v.model} ({v.year})")
    print(f"      Cliente: {client_name} | Estado: {v.status}")

def print_client(c):
    print(f"  [{c.client_id}] {c.name} - Tel: {c.phone}")

def main():
    taller = Taller()

    while True:
        print("\n Sistema de Gestión de Taller")
        print("1) Registrar Cliente")
        print("2) Registrar Vehículo (Ingreso)")
        print("3) Buscar Vehículo")
        print("4) Ver Vehículos en Taller (Estado)")
        print("5) Iniciar Reparación")
        print("6) Finalizar Reparación (Marcar Listo)")
        print("7) Entregar Vehículo")
        print("8) Listar Clientes")
        print("0) Salir")
        opt = input("Opción: ").strip()

        try:
            if opt == "1":
                n = input("Nombre del cliente: ")
                p = input("Teléfono: ")
                c = taller.add_client(n, p)
                print("Cliente registrado:")
                print_client(c)

            elif opt == "2":
                c_id = int(input("ID del Cliente (Dueño): "))
                p = input("Placa: ")
                m = input("Marca: ")
                mo = input("Modelo: ")
                y = int(input("Año: "))
                v = taller.register_vehicle(c_id, p, m, mo, y)
                client = taller.find_client_by_id(v.client_id)
                print("Vehículo ingresado:")
                print_vehicle(v, client.name if client else "Desconocido")

            elif opt == "3":
                q = input("Buscar por Placa/Marca/Modelo: ")
                results = taller.search_vehicles(q)
                if not results:
                    print("Sin resultados.")
                else:
                    print("Resultados:")
                    for v in results:
                        client = taller.find_client_by_id(v.client_id)
                        print_vehicle(v, client.name if client else "Desconocido")

            elif opt == "4":
                s = input("Ver estados (INGRESADO/EN_REPARACION/LISTO): ").upper()
                v_list = taller.list_by_status(s)
                if not v_list:
                    print(f"No hay vehículos en estado '{s}'.")
                else:
                    print(f"Vehículos en estado '{s}':")
                    for v in v_list:
                        client = taller.find_client_by_id(v.client_id)
                        print_vehicle(v, client.name if client else "Desconocido")

            elif opt == "5":
                v_id = int(input("ID del vehículo a iniciar reparación: "))
                taller.start_repair(v_id)
                print("¡Reparación iniciada!")

            elif opt == "6":
                v_id = int(input("ID del vehículo a finalizar: "))
                taller.finish_repair(v_id)
                print("¡Reparación finalizada, vehículo LISTO para entrega!")

            elif opt == "7":
                v_id = int(input("ID del vehículo a entregar: "))
                taller.deliver_vehicle(v_id)
                print("¡Vehículo entregado y marcado como ENTREGADO!")

            elif opt == "8":
                if not taller.clients:
                    print("No hay clientes registrados.")
                else:
                    print("Clientes:")
                    for c in taller.clients:
                        print_client(c)

            elif opt == "0":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida.")
        except Exception as e:
            print(f"[Error] {e}")

if __name__ == "__main__":
    main()