# Relational Databases with SQLAlchemy Project

## About
This was an assignment completed for Coding Temple as part of the Software Engineering bootcamp. We were tasked with creating different tables, setting up relationships, and performing basic CRUD operations to practice creating and managing a relational database using Python and SQLAlchemy. 

## Key Learnings

- How to set up a SQLite database using SQLAlchemy's `create_engine` and bind it to a session with `sessionmaker`
- How to define database tables as Python classes by inheriting from `declarative_base`, and map columns using `Mapped` and `mapped_column`
- How to set up one-to-many relationships between tables using `ForeignKey` and `relationship`, and how `back_populates` keeps both sides of the relationship in sync
- That SQLAlchemy model constructors require keyword arguments, not positional ones
- How to use `session.add()` and `session.add_all()` to stage records, and that `session.commit()` is what actually saves them to the database
- How to read data back from the database using `session.query()`, and how to access related objects through the relationship (like `order.user.name`) without writing a JOIN manually
- How to update a record by querying it, changing an attribute directly, and committing, with no explicit UPDATE query needed
- How to delete a record with `session.delete()`, and that you have to query the object first since the session needs a live object, not just an ID
- That deleting a parent record with child records attached will cause an `IntegrityError` if the foreign key is non-nullable, and how `cascade="all, delete-orphan"` on the relationship fixes that by automatically deleting the children
- How to filter queries using `.filter()` and count results using `.count()`, which runs a `SELECT COUNT(*)` without loading all rows into memory
- How to use `Base.metadata.drop_all()` and `Base.metadata.create_all()` to reset and rebuild the schema on each run during development
