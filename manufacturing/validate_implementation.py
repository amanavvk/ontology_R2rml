from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF, XSD
import sqlite3

def validate_database():
    conn = sqlite3.connect('manufacturing.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT sql FROM sqlite_master 
        WHERE type='table' AND name='Machine'
    """)
    machine_schema = cursor.fetchone()[0]
    print("\nMachine Table Schema:")
    print(machine_schema)

    cursor.execute("""
        SELECT sql FROM sqlite_master 
        WHERE type='table' AND name='Production'
    """)
    production_schema = cursor.fetchone()[0]
    print("\nProduction Table Schema:")
    print(production_schema)

    print("\nChecking Relationships...")
    cursor.execute("""
        SELECT COUNT(*) FROM Production p
        LEFT JOIN Machine m ON p.MachineID = m.MachineID
        WHERE m.MachineID IS NULL
    """)
    MachineIdNull = cursor.fetchone()[0]
    print(f"MachineIdNll Records: {MachineIdNull}")
    
    conn.close()

def validate_rdf_output():
    g = Graph()
    g.parse("output.ttl", format="turtle")
    
    # Defining namespaces
    ex = Namespace("http://example.com/ns#")

    machines = len(list(g.subjects(RDF.type, ex.Machine)))
    productions = len(list(g.subjects(RDF.type, ex.ProductionRecord)))
    
    print(f"\nFound {machines} machines and {productions} production records")
    
    # Validating datatypes
    for s, o in g.triples((None, ex.installDate, None)):
        if not isinstance(o, Literal) or o.datatype != XSD.date:
            print(f"Warning: Invalid date {s}")
            
    for s, p, o in g.triples((None, ex.timestamp, None)):
        if not isinstance(o, Literal) or o.datatype != XSD.dateTime:
            print(f"Warning: Invalid datetime{s}")

def validate_iot_integration():
    print("\n3. Validating IoT Integration...")
    g = Graph()
    g.parse("manufacturing_with_iot.ttl", format="turtle")
    
    # Define namespaces
    iot = Namespace("http://example.com/iot#")
    
    # Check sensor readings
    readings = len(list(g.subjects(RDF.type, iot.SensorReading)))
    print(f"\nFound {readings} IoT sensor readings")
    
    # Validate sensor data
    print("\nValidating Sensor Data...")
    for reading in g.subjects(RDF.type, iot.SensorReading):
        temp = g.value(reading, iot.temperature)
        vib = g.value(reading, iot.vibration)
        power = g.value(reading, iot.powerConsumption)
        
        if not all([temp, vib, power]):
            print(f"Warning: Incomplete sensor data in {reading}")

def main():
    validate_database()
    validate_rdf_output()
    validate_iot_integration()

if __name__ == "__main__":
    main()
