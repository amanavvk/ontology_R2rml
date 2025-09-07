import sqlite3

def setup_test_database():
    
    print("Setting up database...")
    conn = sqlite3.connect('manufacturing.db')
    cursor = conn.cursor()
    cursor.execute('''DROP TABLE IF EXISTS Machine''')
    cursor.execute('''DROP TABLE IF EXISTS Production''')
    #from case study only
    cursor.execute('''
    CREATE TABLE Machine (
        MachineID VARCHAR(50) PRIMARY KEY,
        Type VARCHAR(100),
        Location VARCHAR(100),
        InstallDate DATE
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE Production (
        ProductionID INT PRIMARY KEY,
        MachineID VARCHAR(50),
        Timestamp DATETIME,
        Output_Quantity INT,
        Quality_Score DECIMAL(5,2)
    )
    ''')
    
    # Inserting sample data
    machines = [
        ('M001', 'CNC Mill', 'Building A', '2023-01-15'),
        ('M002', 'Lathe', 'Building B', '2023-02-20'),
        ('M003', 'Robot Arm', 'Building A', '2023-03-10')
    ]
    
    production = [
        (1, 'M001', '2023-09-06T10:30:00', 100, 98.5),
        (2, 'M001', '2023-09-06T11:30:00', 95, 97.8),
        (3, 'M002', '2023-09-06T10:45:00', 80, 99.1),
        (4, 'M003', '2023-09-06T12:00:00', 120, 96.5)
    ]
    
    cursor.executemany('INSERT INTO Machine VALUES (?,?,?,?)', machines)
    cursor.executemany('INSERT INTO Production VALUES (?,?,?,?,?)', production)
    
    conn.commit()
    conn.close()

def show_mapping_results():
    conn = sqlite3.connect('manufacturing.db')
    cursor = conn.cursor()
    
    # Prepare output
    output = []
    output.append("@prefix ex: <http://example.com/ns#> .")
    output.append("@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .")
    
    print("\n RDF Output generating..")
    print()
    
    # Mapping Machine data
    cursor.execute('SELECT * FROM Machine')
    for row in cursor.fetchall():
        machine_ttl = f"""
# Machine {row[0]}
<http://example.com/machine/{row[0]}>
    a ex:Machine ;
    ex:machineID "{row[0]}" ;
    ex:type "{row[1]}" ;
    ex:location "{row[2]}" ;
    ex:installDate "{row[3]}"^^xsd:date .
        """
        output.append(machine_ttl)
    
    # Mapping Production
    cursor.execute('SELECT * FROM Production')
    for row in cursor.fetchall():
        prod_ttl = f"""
# Production Record {row[0]}
<http://example.com/production/{row[0]}>
    a ex:ProductionRecord ;
    ex:productionID {row[0]} ;
    ex:machine <http://example.com/machine/{row[1]}> ;
    ex:timestamp "{row[2]}"^^xsd:dateTime ;
    ex:outputQuantity {row[3]} ;
    ex:qualityScore {row[4]} .
        """
        output.append(prod_ttl)
    
    conn.close()

    output_file = "output.ttl"
    with open(output_file, "w") as f:
        f.write("\n".join(output))
    
    print(f"RDF output saved to {output_file}")
    print("\nContent of the TTL file:")
    print("\n".join(output))

if __name__ == "__main__":
    setup_test_database()
    show_mapping_results()
