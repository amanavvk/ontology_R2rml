from rdflib import Graph, Namespace, Literal, URIRef
from rdflib.namespace import RDF, RDFS, OWL, XSD

def create_ecommerce_ontology():
    g = Graph()

    eco = Namespace("http://www.semanticweb.org/ecommerce/ontology#")
    schema = Namespace("http://schema.org/")
    gr = Namespace("http://purl.org/goodrelations/v1#")
    
    g.bind("eco", eco)
    g.bind("schema", schema)
    g.bind("gr", gr)
    
    # Product Category
    g.add((eco.Product, RDF.type, OWL.Class))
    g.add((eco.Category, RDF.type, OWL.Class))
    g.add((eco.ElectronicsCategory, RDF.type, OWL.Class))
    g.add((eco.ElectronicsCategory, RDFS.subClassOf, eco.Category))
    g.add((eco.ClothingCategory, RDF.type, OWL.Class))
    g.add((eco.ClothingCategory, RDFS.subClassOf, eco.Category))
    
    # Inventory and Pricing
    g.add((eco.Inventory, RDF.type, OWL.Class))
    g.add((eco.Price, RDF.type, OWL.Class))
    g.add((eco.Recommendation, RDF.type, OWL.Class))
    
    # Object Properties
    object_properties = {
        'hasCategory': (eco.Product, eco.Category),
        'hasInventory': (eco.Product, eco.Inventory),
        'hasPrice': (eco.Product, eco.Price),
        'relatedProduct': (eco.Product, eco.Product),
        'recommendedWith': (eco.Product, eco.Product)
    }
    
    for prop, (domain, range_) in object_properties.items():
        prop_uri = eco[prop]
        g.add((prop_uri, RDF.type, OWL.ObjectProperty))
        g.add((prop_uri, RDFS.domain, domain))
        g.add((prop_uri, RDFS.range, range_))
    
    # Data Properties
    data_properties = {
        'productName': (eco.Product, XSD.string),
        'productDescription': (eco.Product, XSD.string),
        'stockLevel': (eco.Inventory, XSD.integer),
        'priceAmount': (eco.Price, XSD.decimal),
        'currency': (eco.Price, XSD.string),
        'sku': (eco.Product, XSD.string),
        'weight': (eco.Product, XSD.decimal)
    }
    
    for prop, (domain, range_) in data_properties.items():
        prop_uri = eco[prop]
        g.add((prop_uri, RDF.type, OWL.DatatypeProperty))
        g.add((prop_uri, RDFS.domain, domain))
        g.add((prop_uri, RDFS.range, range_))
    
    laptop = URIRef(eco + "Laptop_X1")
    g.add((laptop, RDF.type, eco.Product))
    g.add((laptop, eco.productName, Literal("Laptop X1")))
    g.add((laptop, eco.hasCategory, eco.ElectronicsCategory))
    g.add((laptop, eco.productDescription, Literal("High-performance laptop")))
    
    phone = URIRef(eco + "Phone_P1")
    g.add((phone, RDF.type, eco.Product))
    g.add((phone, eco.productName, Literal("Phone P1")))
    g.add((phone, eco.hasCategory, eco.ElectronicsCategory))
    g.add((phone, eco.productDescription, Literal("Smartphone with 5G")))
    
    tshirt = URIRef(eco + "TShirt_Classic")
    g.add((tshirt, RDF.type, eco.Product))
    g.add((tshirt, eco.productName, Literal("Classic T-Shirt")))
    g.add((tshirt, eco.hasCategory, eco.ClothingCategory))

    g.add((laptop, eco.recommendedWith, phone))
    g.add((phone, eco.recommendedWith, laptop))

    laptop_inv = URIRef(eco + "Laptop_X1_Inventory")
    g.add((laptop_inv, RDF.type, eco.Inventory))
    g.add((laptop_inv, eco.stockLevel, Literal(5)))
    g.add((laptop, eco.hasInventory, laptop_inv))
    
    laptop_price = URIRef(eco + "Laptop_X1_Price")
    g.add((laptop_price, RDF.type, eco.Price))
    g.add((laptop_price, eco.priceAmount, Literal(999.99)))
    g.add((laptop_price, eco.currency, Literal("USD")))
    g.add((laptop, eco.hasPrice, laptop_price))
    
    g.serialize("ecommerce_ontology.owl", format="xml")
    
    return g

if __name__ == "__main__":
    g = create_ecommerce_ontology()
