from rdflib import Graph, Namespace
from rdflib.namespace import RDF, RDFS, OWL

def run_sparql_queries():
    g = Graph()
    g.parse("ecommerce_ontology.owl", format="xml")
    eco = Namespace("http://www.semanticweb.org/ecommerce/ontology#")

    # Query 1: Demonstrate hierarchical classification
    print("\nQuery 1: Show product categories and their hierarchy")
    q1 = """
    PREFIX eco: <http://www.semanticweb.org/ecommerce/ontology#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

    SELECT ?category ?parentCategory
    WHERE {
        ?category rdf:type owl:Class .
        OPTIONAL { ?category rdfs:subClassOf ?parentCategory }
    }
    """
    print("Categories and their hierarchy:")
    for row in g.query(q1):
        if row.parentCategory:
            print(f"Category: {row.category} is a subcategory of {row.parentCategory}")
        else:
            print(f"Base category: {row.category}")

    # Query 2: Product relationships and recommendations
    print("\nQuery 2: Product recommendations and relationships")
    q2 = """
    PREFIX eco: <http://www.semanticweb.org/ecommerce/ontology#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

    SELECT ?product ?productName ?recommendedProduct ?recProductName
    WHERE {
        ?product eco:recommendedWith ?recommendedProduct .
        ?product eco:productName ?productName .
        ?recommendedProduct eco:productName ?recProductName .
    }
    """
    print("Product recommendations:")
    for row in g.query(q2):
        print(f"'{row.productName}' is recommended with '{row.recProductName}'")

    # Query 3: Inventory management - Low stock alert
    print("\nQuery 3: Inventory management - Products with low stock (less than 10)")
    q3 = """
    PREFIX eco: <http://www.semanticweb.org/ecommerce/ontology#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

    SELECT ?productName ?stockLevel
    WHERE {
        ?product rdf:type eco:Product .
        ?product eco:productName ?productName .
        ?product eco:hasInventory ?inv .
        ?inv eco:stockLevel ?stockLevel .
        FILTER (?stockLevel < 10)
    }
    ORDER BY ?stockLevel
    """
    print("Low stock products:")
    for row in g.query(q3):
        print(f"WARNING: '{row.productName}' has low stock: {row.stockLevel} units")

    # Query 4: Price range analysis
    print("\nQuery 4: Price analysis - Products with price details")
    q4 = """
    PREFIX eco: <http://www.semanticweb.org/ecommerce/ontology#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

    SELECT ?productName ?priceAmount ?currency
    WHERE {
        ?product rdf:type eco:Product .
        ?product eco:productName ?productName .
        ?product eco:hasPrice ?price .
        ?price eco:priceAmount ?priceAmount .
        ?price eco:currency ?currency .
    }
    ORDER BY ?priceAmount
    """
    print("Product prices:")
    for row in g.query(q4):
        print(f"Product: {row.productName}, Price: {row.priceAmount} {row.currency}")

    # Query 5: Complete product information
    print("\nQuery 5: Complete product information with all details")
    q5 = """
    PREFIX eco: <http://www.semanticweb.org/ecommerce/ontology#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

    SELECT ?productName ?category ?priceAmount ?currency ?stockLevel ?description
    WHERE {
        ?product rdf:type eco:Product .
        ?product eco:productName ?productName .
        ?product eco:hasCategory ?category .
        OPTIONAL {
            ?product eco:hasPrice ?price .
            ?price eco:priceAmount ?priceAmount .
            ?price eco:currency ?currency .
        }
        OPTIONAL {
            ?product eco:hasInventory ?inv .
            ?inv eco:stockLevel ?stockLevel .
        }
        OPTIONAL {
            ?product eco:productDescription ?description .
        }
    }
    """
    print("Complete product details:")
    for row in g.query(q5):
        print(f"\nProduct: {row.productName}")
        print(f"Category: {row.category}")
        if row.priceAmount and row.currency:
            print(f"Price: {row.priceAmount} {row.currency}")
        if row.stockLevel:
            print(f"Stock Level: {row.stockLevel}")
        if row.description:
            print(f"Description: {row.description}")

if __name__ == "__main__":
    run_sparql_queries()
