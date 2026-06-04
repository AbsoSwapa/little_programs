import os
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship
from eralchemy import render_er

Base = declarative_base()

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    orders = relationship("Order", back_populates="user")

class Product(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    orders = relationship("Order", back_populates="product")

class Order(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="orders")

engine = create_engine("sqlite:///shop.db", echo=False)
Base.metadata.create_all(engine)

try:
    render_er(Base, "er_diagram.png")
    print("Сохранена как png")
except Exception as e:
    print(f"Не удалось создать ER: {e}")

Session = sessionmaker(bind=engine)
session = Session()

if not session.query(User).first():
    user = User(name="Иван", email="email@example.com")
    product1 = Product(name="Ноутбук", price=50000.0)
    product2 = Product(name = "Мышь", price=1500.0)
    session.add_all([user, product1, product2])
    session.commit()

    order = Order(user_id=user.id)
    session.add(order)
    session.commit()

    order_item1 = OrderItem(order_id=order.id, product_id=product1.id, quantity=1)
    order_item2 = OrderItem(order_id=order.id, product_id=product2.id, quantity=2)
    session.add_all([order_item1, order_item2])
    session.commit()
    print("Тестовые данные добавлены")

session.close()