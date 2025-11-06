from dataclasses import dataclass, field

@dataclass
class Client:
    client_id: int
    name: str
    phone: str

@dataclass
class Vehicle:
    vehicle_id: int
    client_id: int
    license_plate: str
    make: str
    model: str
    year: int
    status: str = field(default="INGRESADO")

    def set_status(self, new_status: str):
        if new_status not in ["INGRESADO", "EN_REPARACION", "LISTO", "ENTREGADO"]:
            raise ValueError("Estado no válido.")
        self.status = new_status