from typing import List

from sqlalchemy import create_engine, String, ForeignKey, Float, Integer, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Mapped, mapped_column, sessionmaker, relationship

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()
 
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key = True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True)

    orders: Mapped[List["Order"]] = relationship(back_populates="user", cascade="all, delete-orphan")

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    price: Mapped[float] = mapped_column(Float)

    orders: Mapped[List["Order"]] = relationship(back_populates="product")

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(Integer)
    status: Mapped[bool] = mapped_column(Boolean)

    user: Mapped["User"] = relationship(back_populates="orders")
    product: Mapped["Product"] = relationship(back_populates="orders")

Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

#Create 2 Users
user_1 = User(name="John", email="jappleseed@email.com")
user_2 = User(name="Kelly", email="kkapoor@gmail.com")

session.add_all([user_1, user_2])

#Create 3 Products
football = Product(
    name="Football", 
    price=11.99
    )
frisbee = Product(
    name="Frisbee", 
    price=7.50
    )
skis = Product(
    name="Skis", 
    price=350.00
    )

session.add_all([football, frisbee, skis])

#Create 4 Orders
order_1 = Order(
    name="Order 1", 
    user_id=1,
    product_id=2,
    quantity=2,
    status=True
)

order_2 = Order(
    name="Order 2",
    user_id=1,
    product_id=3,
    quantity=1,
    status=False

)

order_3 = Order(
    name="Order 3",
    user_id=2,
    product_id=1,
    quantity=3,
    status=False
)

order_4 = Order(
    name="Order 4",
    user_id=2,
    product_id=2,
    quantity=4,
    status=True
)

session.add_all([order_1, order_2, order_3, order_4])
session.commit()

#Retrieve all users
users = session.query(User).all()
for user in users:
    print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")

#Retrieve all products
products = session.query(Product).all()
for product in products:
    print(f"ID: {product.id} | Name: {product.name} | Price: {product.price}")

#Retrieve all orders
orders = session.query(Order).all()
for order in orders:
    print(f"ID: {order.id} | User Name: {order.user.name} | Product Name: {order.product.name} | Quantity: {order.quantity} | Shipped: {order.status}")

#Change Price on Product
frisbee = session.query(Product).filter(Product.name == "Frisbee").first()
frisbee.price = 8.99
session.commit()
print(f"Updated Frisbee price: {frisbee.price}")

#Count User Orders
users = session.query(User).all()
for user in users:
    order_count = session.query(Order).filter(Order.user_id == user.id).count()
    print(f"{user.name} has {order_count} order(s)")

#Delete User
user_1 = session.query(User).filter(User.id == 1).first()
session.delete(user_1)
session.commit()
print(f"Deleted user: {user_1.name}")

#Query and print unshipped orders
unshipped_orders = session.query(Order).filter(Order.status == False).all()
for order in unshipped_orders:
    print(f"ID: {order.id} | User Name: {order.user.name} | Product Name: {order.product.name} | Quantity: {order.quantity} | Shipped: {order.status}")








