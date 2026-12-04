# Lesson 14 (Web + AI)
## Тема: Flask + SQLAlchemy: ORM 

### Теоретична частина:
- ORM: замість SQL-рядків — Python-класи та методи 
- pip install flask-sqlalchemy db = SQLAlchemy(app), db.Model, db.Column, db.Integer, db.String 
db.create_all() — автоматично створює таблиці 
- CRUD через ORM: db.session.add(), db.session.commit(), .query.all(), .query.get(id), .query.filter_by(), db.session.delete(obj) 
- Відносини: db.relationship, db.ForeignKey 

### Практична частина:
Блог через SQLAlchemy: модель Post(id, title, body, created_at)<br>
Сторінки: / (всі пости), /post/<id> (один),  /new (форма), /delete/<id>



### ORM
Object-relational mapping (ORM) is a concept in the field of Database Management Systems (DBMS),
addressing the bridge between the object-oriented programming approach and relational databases.
ORM is useful in data interaction simplification, code optimization, and smooth blending of applications and databases.


_Object-Relational Database Management System - ORDBMS_
Object-relational database management system further enhances the functionalities 
of a relational database by incorporating object-oriented principles.

**Object-Oriented Paradigm**: 
ORM focuses on OOP principles that data and behavior are encapsulated within objects. In ORM, database entities are 
mapped to objects and developers use objects to interact and manipulate data in a fairly easy way.

**Mapping**: 
The main purpose of ORM is object mapping to database tables and back. The mapping is defined through the metadata 
which represents interconnections between objects and the corresponding database schemas. Metadata of ORM frameworks
is used for the generation of SQL queries and management of data flow between the application and the database.

**Entity Mapping**<br>
The first initialization step in the Object-Relational Mapping (ORM) process is to identify entities from the 
object-oriented model and match them with corresponding tables in the relational database. Developers specify objects or classes
for business entities in their code. 

**Relationship Mapping**<br>
Having entities mapped the next important stage is to provide relations between them and structuring the relational database schema accordingly.
ORM frameworks provide functions that enable us to represent the relationship between entities like one-to-one, 
one-to-many, and many-to-many. Relationships are transformed into foreign keys, 
which allow the data to be kept both consistent and valid even when stored in tables that could be related.

**Data Type Mapping**<br>
Data mapping is the practice of an object-oriented model mapping the data type to the database. ORM frameworks handle the conversion of data types.
- Enable the objects of the application to align with the data types
- It ensures cohesion and preventing data type mismatches that will result in errors.

### Flask-SQLAlchemy

[Documentation](https://flask-sqlalchemy.readthedocs.io)

**Install flask-sqlalchemy**:
- <code>pip install Flask-SQLAlchemy</code>

**Base model**<br>
First create the db object using the SQLAlchemy constructor.
Pass a subclass of either DeclarativeBase or DeclarativeBaseNoMeta to the constructor.

```
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

```

**Configuring the extention and main app**<br>
The next step is to connect the extension to your Flask app.
The only required Flask app config is the SQLALCHEMY_DATABASE_URI key.
That is a connection string that tells SQLAlchemy what database to connect to.

```
# create the app
app = Flask(__name__)
# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
# OR 'sqlite:///:memory:'
# initialize the app with the extension
db.init_app(app)
```

**Defining Models**<br>
Subclass db.Model to create a model class. Unlike plain SQLAlchemy, Flask-SQLAlchemy’s 
model will automatically generate a table name if ___tablename___ is not set and a primary key column is defined.

```
from sqlalchemy.orm import Mapped, mapped_column

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str]

```

The old format of defining columns were: 
```
class User(db.Model):
    id = Column("user_id")
```

**Defining Tables**<br>
Create instances of db.Table to define tables. The class takes a table name, then any
columns and other table parts such as columns and constraints. Unlike plain SQLAlchemy, the metadata argument is not 
required. A metadata will be chosen based on the bind_key argument, or the default will be used.

_A common reason to create a table directly is when defining many to many relationships._

```
import sqlalchemy as sa

user_book_m2m = db.Table(
    "user_book",
    sa.Column("user_id", sa.ForeignKey(User.id), primary_key=True),
    sa.Column("book_id", sa.ForeignKey(Book.id), primary_key=True),
)
```


**Creating tables**<br>
```
with app.app_context(): # for the batabase configs
    db.create_all()
```


**Reflecting Tables**<br>
If you are connecting to a database that already has tables, SQLAlchemy can detect that
schema and create tables with columns automatically. This is called reflection.

```
with app.app_context():
    db.reflect()

# From the default bind key
class Book(db.Model):
    __table__ = db.metadata.tables["book"]

# From an "auth" bind key
class User(db.Model):
    __table__ = db.metadatas["auth"].tables["user"]
```


### Modifying and Querying Data
Using **session**<br>


**Insert, Update, Delete**<br>

_To insert data, pass the model object to db.session.add():_

```
user = User()
db.session.add(user)
```

**To update data, modify attributes on the model objects:**<br>

```
user.verified = True
```

**To delete data, pass the model object to db.session.delete():**<br>

```
db.session.delete(user)
```

**SAVE CHANGES**<br>

```
db.session.commit()
```


**Selecting data**<br>
Queries are executed through db.session.execute(). They can be constructed using select(). 
Executing a select returns a Result object that has many methods for working with the returned rows.

```
user = db.session.execute(db.select(User).filter_by(username=username)).scalar_one()
users = db.session.execute(db.select(User).order_by(User.username)).scalars()
```


**Queries for Views**<br>
If you write a Flask view function it’s often useful to return a 404 Not Found error for missing entries. Flask-SQLAlchemy provides some extra query methods.
- _SQLAlchemy.get_or_404()_ will raise a 404 if the row with the given id doesn’t exist, otherwise it will return the instance.
- _SQLAlchemy.first_or_404()_ will raise a 404 if the query does not return any results, otherwise it will return the first result.
- _SQLAlchemy.one_or_404()_ will raise a 404 if the query does not return exactly one result, otherwise it will return the result.

