
from rdflib import Graph, Namespace, Literal, URIRef
from rdflib.namespace import RDF, XSD
from datetime import datetime

ex = Namespace("http://example.com/ns#")
iot = Namespace("http://example.com/iot#")

def load_existing_rdf():
    g = Graph()
    g.parse("output.ttl", format="turtle")
    return g

def simulate_iot_data():
    iot_data = {
        "M001": {  # CNC
            "temperature": 45.5,  # C
            "vibration": 0.15,    # m/s
            "power_consumption": 2.8  # kW
        },
        "M002": {  # Lathe
            "temperature": 52.3,
            "vibration": 0.22,
            "power_consumption": 3.1
        },
        "M003": {  # Robot Arm
            "temperature": 39.8,
            "vibration": 0.08,
            "power_consumption": 1.9
        }
    }
    return iot_data

def integrate_iot_data(g, iot_data):
    print("\nIntegrating IoT data with manufacturing data...")

    current_time = datetime.now().isoformat()
    
    for machine_id, sensors in iot_data.items():
        reading_uri = URIRef(f"http://example.com/iot/reading/{machine_id}_{current_time}")
        machine_uri = URIRef(f"http://example.com/machine/{machine_id}")

        g.add((reading_uri, RDF.type, iot.SensorReading))
        g.add((reading_uri, iot.timestamp, Literal(current_time, datatype=XSD.dateTime)))
        g.add((reading_uri, iot.machine, machine_uri))

        g.add((reading_uri, iot.temperature, Literal(sensors["temperature"])))
        g.add((reading_uri, iot.vibration, Literal(sensors["vibration"])))
        g.add((reading_uri, iot.powerConsumption, Literal(sensors["power_consumption"])))

def show_integrated_data(g):
    # Query 1: Getting Machine Statues
    q1 = """
    PREFIX ex: <http://example.com/ns#>
    PREFIX iot: <http://example.com/iot#>
    
    SELECT ?machineID ?type ?temp ?vib ?power ?lastOutput ?quality
    WHERE {
        ?machine ex:machineID ?machineID ;
                 ex:type ?type .
        # Get IoT data
        ?reading iot:machine ?machine ;
                 iot:temperature ?temp ;
                 iot:vibration ?vib ;
                 iot:powerConsumption ?power .
        # Get latest production data
        ?prod ex:machine ?machine ;
              ex:outputQuantity ?lastOutput ;
              ex:qualityScore ?quality .
    }
    """
    for row in g.query(q1):
        print(f"Machine: {row.machineID} ({row.type})")
        print(f"Temperature: {row.temp}°C")
        print(f"Vibration: {row.vib} m/s")
        print(f"Power Usage: {row.power} kW")
        print(f"Last Output: {row.lastOutput} units")
        print(f"Quality Score: {row.quality}")

def save_integrated_data(g):
    output_file = "manufacturing_with_iot.ttl"
    g.serialize(output_file, format="turtle")
    print(f"\nIntegrated data saved to {output_file}")

def main():
    # Loading Man Data
    g = load_existing_rdf()
    print("Loaded existing manufacturing data")
    
    # then Getting IOT 
    iot_data = simulate_iot_data()
    print("Simulated IoT sensor data")
    
    # Integrating IoT data with manufacturing data
    integrate_iot_data(g, iot_data)
    show_integrated_data(g)
    save_integrated_data(g)

if __name__ == "__main__":
    main()
