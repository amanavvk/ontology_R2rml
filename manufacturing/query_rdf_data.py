from rdflib import Graph, Namespace
ex = Namespace("http://example.com/ns#")

def load_rdf_data():
    g = Graph()
    g.parse("output.ttl", format="turtle")
    g.parse("manufacturing_with_iot.ttl", format="turtle")
    return g

def run_queries(g):
    print("\n1. List of all machines and their types:")
    query1 = """
    PREFIX ex: <http://example.com/ns#>
    
    SELECT ?machineID ?type ?location
    WHERE {
        ?machine a ex:Machine ;
                ex:machineID ?machineID ;
                ex:type ?type ;
                ex:location ?location .
    }
    ORDER BY ?machineID
    """
    for row in g.query(query1):
        print(f"Machine {row.machineID}: {row.type} in {row.location}")

    print("\n2. Production records with quality scores above 98:")
    query2 = """
    PREFIX ex: <http://example.com/ns#>
    
    SELECT ?prodID ?machineID ?quality
    WHERE {
        ?prod a ex:ProductionRecord ;
              ex:productionID ?prodID ;
              ex:qualityScore ?quality ;
              ex:machine ?machine .
        ?machine ex:machineID ?machineID .
        FILTER(?quality > 98)
    }
    ORDER BY DESC(?quality)
    """
    for row in g.query(query2):
        print(f"Production {row.prodID} on Machine {row.machineID}: Quality Score {row.quality}")

    print("\n3. Machine production statistics:")
    query3 = """
    PREFIX ex: <http://example.com/ns#>
    
    SELECT ?machineID ?type 
           (COUNT(?prod) as ?totalProductions) 
           (AVG(?quality) as ?avgQuality)
           (SUM(?quantity) as ?totalOutput)
    WHERE {
        ?machine a ex:Machine ;
                ex:machineID ?machineID ;
                ex:type ?type .
        ?prod ex:machine ?machine ;
              ex:qualityScore ?quality ;
              ex:outputQuantity ?quantity .
    }
    GROUP BY ?machineID ?type
    ORDER BY ?machineID
    """
    for row in g.query(query3):
        print(f"\nMachine {row.machineID} ({row.type}):")
        print(f"  Total Productions: {row.totalProductions}")
        print(f"  Average Quality: {float(row.avgQuality):.2f}")
        print(f"  Total Output: {row.totalOutput} units")

    print("\n4. Latest IoT readings for each machine:")
    query4 = """
    PREFIX ex: <http://example.com/ns#>
    PREFIX iot: <http://example.com/iot#>
    
    SELECT ?machineID ?temp ?vibration ?power
    WHERE {
        ?reading a iot:SensorReading ;
                iot:machine ?machine ;
                iot:temperature ?temp ;
                iot:vibration ?vibration ;
                iot:powerConsumption ?power .
        ?machine ex:machineID ?machineID .
    }
    ORDER BY ?machineID
    """
    for row in g.query(query4):
        print(f"\nMachine {row.machineID}:")
        print(f"  Temperature: {float(row.temp):.1f}°C")
        print(f"  Vibration: {float(row.vibration):.3f} m/s")
        print(f"  Power Consumption: {float(row.power):.1f} kW")

    print("\n5. Machines with high temperature and recent quality issues:")
    query5 = """
    PREFIX ex: <http://example.com/ns#>
    PREFIX iot: <http://example.com/iot#>
    
    SELECT ?machineID ?temp ?quality
    WHERE {
        ?reading a iot:SensorReading ;
                iot:machine ?machine ;
                iot:temperature ?temp .
        ?machine ex:machineID ?machineID .
        ?prod ex:machine ?machine ;
              ex:qualityScore ?quality .
        FILTER(?temp > 45 && ?quality < 98)
    }
    ORDER BY DESC(?temp)
    """
    for row in g.query(query5):
        print(f"Machine {row.machineID}: Temperature {float(row.temp):.1f}°C, Quality Score {float(row.quality):.1f}")

def main():
    print("Loading RDF data...")
    g = load_rdf_data()
    print(f"Loaded {len(g)} triples")
    
    print("\nRunning example queries...")
    run_queries(g)

if __name__ == "__main__":
    main()
