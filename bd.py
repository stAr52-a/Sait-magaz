from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

sql_script = """
CREATE TABLE PaymentType (
    Id INTEGER PRIMARY KEY,
    Name TEXT
);

CREATE TABLE Product (
    Id INTEGER PRIMARY KEY,
    Name TEXT,
    Photos TEXT,
    Type TEXT,
    Cost REAL,
    Description TEXT
);

-- ... и так далее для всех таблиц
"""

with open('create_tables.sql', 'w') as f:
    f.write(sql_script)

Base = declarative_base()

class PaymentType(Base):
    __tablename__ = 'paymenttype'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class OrderType(Base):
    __tablename__ = 'ordertype'
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Size(Base):
    __tablename__ = 'size'
    id = Column(Integer, primary_key=True)
    name = Column(String)  # Например: XS, S, M, L

class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    photos = Column(String)  # Можно хранить путь или JSON со списком фото
    type = Column(String)
    cost = Column(Float)
    description = Column(Text)

class Shop(Base):
    __tablename__ = 'shop'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    # address и другие поля

class Person(Base):
    __tablename__ = 'person'
    id = Column(Integer, primary_key=True)
    name = Column(String)

# Связующая таблица для товаров и размеров (Many-to-Many)
class ProductSize(Base):
    __tablename__ = 'productsize'
    id_product = Column(Integer, ForeignKey('product.id'), primary_key=True)
    id_size = Column(Integer, ForeignKey('size.id'), primary_key=True)

# Таблица остатков на складе
class Storage(Base):
    __tablename__ = 'storage'
    id_shop = Column(Integer, ForeignKey('shop.id'), primary_key=True)
    id_product = Column(Integer, ForeignKey('product.id'), primary_key=True)
    amount = Column(Integer)

# Корзина / Заказы
class Order(Base):
    __tablename__ = 'order'
    id = Column(Integer, primary_key=True)
    paymenttype = Column(Integer, ForeignKey('paymenttype.id'))
    type = Column(Integer, ForeignKey('ordertype.id'))
    # Дополнительно: дата, статус и т.д.

class Cart(Base):
    __tablename__ = 'cart'
    id_person = Column(Integer, ForeignKey('person.id'), primary_key=True)
    id_order = Column(Integer, ForeignKey('order.id'), primary_key=True)
    id_size = Column(Integer, ForeignKey('size.id'), primary_key=True)
    id_product = Column(Integer, ForeignKey('product.id'), primary_key=True)
    amount = Column(Integer)

# Создание движка и таблиц
engine = create_engine('sqlite:///mydatabase.db')  # Пример для SQLite
Base.metadata.create_all(engine)