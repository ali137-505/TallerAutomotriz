from flask import Flask, render_template, request, redirect, url_for, flash
from taller import Taller
from models import Client, Vehicle

app = Flask(__name__)
app.secret_key = "taller-key"

taller = Taller()

def seed_if_empty():
    if not taller.clients and not taller.vehicles:
        taller.add_client("Pedro Martínez", "555-1234")
        taller.add_client("Sofía López", "555-5678")
        taller.add_client("Juan García", "555-9012")
        
        taller.register_vehicle(1, "ABC1234", "Nissan", "Sentra", 2018)
        taller.register_vehicle(2, "XYZ9876", "Honda", "CRV", 2022)
        v3 = taller.register_vehicle(3, "DEF5678", "Ford", "F-150", 2015)

        taller.start_repair(v3.vehicle_id)

@app.route("/")
def index():
    seed_if_empty()
    totals = {
        "vehicles": len(taller.vehicles),
        "clients": len(taller.clients),
        "pending": len(taller.list_by_status("INGRESADO")),
        "in_repair": len(taller.list_by_status("EN_REPARACION"))
    }
    return render_template("index.html", totals=totals)

@app.route("/clients", methods=["GET", "POST"])
def clients():
    seed_if_empty()
    if request.method == "POST":
        try:
            name = request.form.get("name", "").strip()
            phone = request.form.get("phone", "").strip()
            if not name or not phone:
                raise ValueError("Nombre y teléfono son requeridos.")
            taller.add_client(name, phone)
            flash("Cliente agregado.", "success")
            return redirect(url_for("clients"))
        except Exception as e:
            flash(str(e), "error")
    return render_template("clients.html", clients=taller.clients)

@app.route("/vehicles", methods=["GET", "POST"])
def vehicles():
    seed_if_empty()
    if request.method == "POST":
        try:
            client_id = int(request.form.get("client_id"))
            plate = request.form.get("license_plate", "").strip()
            make = request.form.get("make", "").strip()
            model = request.form.get("model", "").strip()
            year = int(request.form.get("year", "0"))
            
            if not plate or not make or not model or not year:
                 raise ValueError("Todos los campos son requeridos.")

            taller.register_vehicle(client_id, plate, make, model, year)
            flash("Vehículo registrado.", "success")
            return redirect(url_for("vehicles"))
        except Exception as e:
            flash(str(e), "error")
    
    q = request.args.get("q", "").strip()
    vehicles = taller.search_vehicles(q) if q else taller.vehicles
    
    for v in vehicles:
        client = taller.find_client_by_id(v.client_id)
        v.client_name = client.name if client else "Desconocido"

    return render_template("vehicles.html", vehicles=vehicles, clients=taller.clients, q=q)

@app.route("/repairs", methods=["GET", "POST"])
def repairs():
    seed_if_empty()
    
    if request.method == "POST":
        action = request.form.get("action")
        vehicle_id = int(request.form.get("vehicle_id"))
        
        try:
            if action == "start":
                taller.start_repair(vehicle_id)
                flash(f"Reparación de ID {vehicle_id} iniciada.", "success")
            elif action == "finish":
                taller.finish_repair(vehicle_id)
                flash(f"Reparación de ID {vehicle_id} marcada como LISTA.", "success")
            elif action == "deliver":
                taller.deliver_vehicle(vehicle_id)
                flash(f"Vehículo ID {vehicle_id} ENTREGADO.", "success")
            
            return redirect(url_for("repairs"))
        except Exception as e:
            flash(str(e), "error")
    
    vehicles_in_shop = [v for v in taller.vehicles if v.status != "ENTREGADO"]
    
    for v in vehicles_in_shop:
        client = taller.find_client_by_id(v.client_id)
        v.client_name = client.name if client else "N/A"

    status_groups = {
        "INGRESADO": taller.list_by_status("INGRESADO"),
        "EN_REPARACION": taller.list_by_status("EN_REPARACION"),
        "LISTO": taller.list_by_status("LISTO"),
    }
    
    vehicles_to_start = [v for v in taller.vehicles if v.status == "INGRESADO"]

    return render_template(
        "repairs.html", 
        status_groups=status_groups, 
        vehicles_to_start=vehicles_to_start
    )

if __name__ == "__main__":
    app.run(debug=True)