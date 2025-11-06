from typing import List, Optional
from models import Client, Vehicle

class Taller:
    def __init__(self):
        self.clients: List[Client] = []
        self.vehicles: List[Vehicle] = []

    def add_client(self, name: str, phone: str) -> Client:
        new_id = (max([c.client_id for c in self.clients]) + 1) if self.clients else 1
        client = Client(client_id=new_id, name=name.strip(), phone=phone.strip())
        self.clients.append(client)
        return client

    def find_client_by_id(self, client_id: int) -> Optional[Client]:
        return next((c for c in self.clients if c.client_id == client_id), None)

    def register_vehicle(self, client_id: int, license_plate: str, make: str, model: str, year: int) -> Vehicle:
        client = self.find_client_by_id(client_id)
        if not client:
            raise ValueError("Cliente no encontrado.")

        new_id = (max([v.vehicle_id for v in self.vehicles]) + 1) if self.vehicles else 1
        vehicle = Vehicle(
            vehicle_id=new_id,
            client_id=client_id,
            license_plate=license_plate.upper().strip(),
            make=make.strip(),
            model=model.strip(),
            year=int(year)
        )
        self.vehicles.append(vehicle)
        return vehicle

    def find_vehicle_by_id(self, vehicle_id: int) -> Optional[Vehicle]:
        return next((v for v in self.vehicles if v.vehicle_id == vehicle_id), None)

    def search_vehicles(self, query: str) -> List[Vehicle]:
        q = query.lower().strip()
        return [v for v in self.vehicles if q in v.license_plate.lower() or q in v.make.lower() or q in v.model.lower()]

    def list_by_status(self, status: str) -> List[Vehicle]:
        return [v for v in self.vehicles if v.status == status]

    def start_repair(self, vehicle_id: int):
        vehicle = self.find_vehicle_by_id(vehicle_id)
        if not vehicle:
            raise ValueError("Vehículo no encontrado.")
        if vehicle.status != "INGRESADO":
            raise ValueError(f"El vehículo ya está en estado {vehicle.status}.")
        vehicle.set_status("EN_REPARACION")

    def finish_repair(self, vehicle_id: int):
        vehicle = self.find_vehicle_by_id(vehicle_id)
        if not vehicle:
            raise ValueError("Vehículo no encontrado.")
        if vehicle.status not in ["INGRESADO", "EN_REPARACION"]:
            raise ValueError("El vehículo no está en reparación para ser finalizado.")
        vehicle.set_status("LISTO")

    def deliver_vehicle(self, vehicle_id: int):
        vehicle = self.find_vehicle_by_id(vehicle_id)
        if not vehicle:
            raise ValueError("Vehículo no encontrado.")
        if vehicle.status != "LISTO":
            raise ValueError("El vehículo debe estar LISTO para ser entregado.")
        vehicle.set_status("ENTREGADO")