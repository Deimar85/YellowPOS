Por què existe run.py?
Porque es el punto de entrada para ejecutar un proyecto o aplicaciòn. Su ùnica funciòn es iniciar Flask
llamando a create_app(), manteniendo separada la ejecuciòn de la configuraciòn.

Què hace create_app()?
Es una Aplicaciòn Factory. Se encarga de crear y configurar la aplicaciòn Flask, inicializando sus
componenentes(configuraciòn, base de datos, rutas y extensiones) antes de devolverla.

Por què usamos SQLAlchemy?
SQLAlchemy es un ORM(Object Relational Mapper) que permite interactuar con la base de datos mediante
objetos de python, reduce la necesidad de escribir sql manual, facilitando el mantenieminto del codigo

Por què PostgreSQL?
Elegimos PostgreSQL por por ser un sistema de base de datos robusto, gratuito, de codigo abierto y
utilizado en aplicaciones profesionales. Se integra muy bien con Flask y facilita su despliegue en la nube