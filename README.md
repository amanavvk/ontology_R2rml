
## R2RML Case Study: Manufacturing Database Integration with IoT Systems

* **Problem**: Bridging the gap between a legacy relational database and an IoT system.
* **Solution**: Designed R2RML mappings to enable semantic interoperability between the two systems.
* **Key Components**:

  * Mapped relational data (e.g., Product, Production, Machine) to RDF format.
  * Integrated IoT data (e.g., sensor readings for temperature, vibration).
  * Validated data consistency across systems using SPARQL queries.

### Files

* `simplified_test.py`: Database creation script.
* `iot_integration.py`: Script for IoT system integration.
* `query_rdf_data.py`: Example SPARQL queries.
* `validate_implementation.py`: Validation suite.
* `manufacturing_mapping.ttl`: R2RML mapping file.
* `output.ttl`: Base manufacturing data.
* `manufacturing_with_iot.ttl`: Integrated IoT data.

---

## E-commerce Ontology

* **Problem**: Designing an ontology to model an e-commerce system (products, categories, pricing, inventory, and recommendations).
* **Solution**: Developed an OWL-based ontology to represent e-commerce concepts and relationships.
* **Key Components**:

  * Defined main classes (Product, Category, Inventory).
  * Mapped object properties (e.g., `hasCategory`, `hasInventory`) and data properties (e.g., `priceAmount`, `productName`).
  * Leveraged existing ontologies (e.g., Schema.org, GoodRelations) for enhanced interoperability.

### Files

* `ecommerce_ontology.py`: Script to generate the OWL file.
* `sparql_queries.py`: Script to query the ontology with sample SPARQL queries.
* `manufacturing_mapping.ttl`: Example ontology file for e-commerce.


### R2RML Case Study

1. Set up the database by running `simplified_test.py`.
2. Integrate IoT system data with `iot_integration.py`.
3. Query the RDF data using `query_rdf_data.py`.
4. Validate the implementation with `validate_implementation.py`.

### E-commerce Ontology

1. Run `ecommerce_ontology.py` to generate the OWL file.
2. Use `sparql_queries.py` to execute example SPARQL queries.
