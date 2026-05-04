from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()

class Supplier(Base):
    __tablename__ = 'suppliers'
    invoice_no = Column(String(50), primary_key=True)
    name = Column(String(100), nullable=False)
    contact = Column(String(30), nullable=False)
    description = Column(Text)

class Category(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text)

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'))
    supplier_invoice = Column(String(50), ForeignKey('suppliers.invoice_no'))
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
    description = Column(Text)
    
    category = relationship("Category")
    supplier = relationship("Supplier")

class Sale(Base):
    __tablename__ = 'sales'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer, nullable=False)
    total_price = Column(Float, nullable=False)
    sale_date = Column(String(20), nullable=False)
    
    product = relationship("Product")

# Database setup
engine = create_engine('sqlite:///inventory_management.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def get_session():
    return Session()

def get_counts():
    session = get_session()
    try:
        from employees import Employee
        employee_count = session.query(Employee).count()
        supplier_count = session.query(Supplier).count()
        category_count = session.query(Category).count()
        product_count = session.query(Product).count()
        sale_count = session.query(Sale).count()
        return employee_count, supplier_count, category_count, product_count, sale_count
    finally:
        session.close()