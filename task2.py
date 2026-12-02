from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

# 1. Models - Idhu thaan Table!
class Customer(Base):
    __tablename__ = 'customers_orm'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

    # One-to-Many Relationship - Join poda vendam!
    orders = relationship("Order", back_populates="customer")

class Order(Base):
    __tablename__ = 'orders_orm'
    id = Column(Integer, primary_key=True)
    amount = Column(Float)
    customer_id = Column(Integer, ForeignKey('customers_orm.id'))

    customer = relationship("Customer", back_populates="orders")

# 2. Engine with Pooling + echo=True (Bonus)
engine = create_engine(
    "postgresql+psycopg2://postgres:your_password@localhost/your_db",
    pool_size=5,      # Eppovum ready ah 5 connection vechirukum
    max_overflow=2,   # Busy na extra 2 connection tharum (Total 7)
    echo=True         # BONUS: Enna SQL generate aagudhu nu kaatum
)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

# 3. One session per request - Global session use panna koodadhu!
def get_session():
    return Session()

# 4. Add 3 customers with 2 orders each
def seed_data():
    session = get_session()
    try:
        c1 = Customer(name="Arun", email="arun@gmail.com", orders=[Order(amount=500), Order(amount=800)])
        c2 = Customer(name="Priya", email="priya@gmail.com", orders=[Order(amount=1200), Order(amount=300)])
        c3 = Customer(name="Meena", email="meena@gmail.com", orders=[Order(amount=2000), Order(amount=1500)])
        session.add_all([c1, c2, c3])
        session.commit()
        print("3 customers + 6 orders added!")
    finally:
        session.close()  # Use pannitu close pannidu - idhu thaan rule!

# 5. Query using relationship - Manual JOIN illa!
def show_orders():
    session = get_session()
    try:
        customer = session.query(Customer).filter_by(name="Arun").first()
        print(f"\n{customer.name} oda orders:")
        for order in customer.orders:  # Idhu thaan relationship magic!
            print(f"  Order {order.id} - {order.amount}")

        # All customers with order counts
        print("\n--- All Customers ---")
        for c in session.query(Customer).all():
            print(f"{c.name} - {len(c.orders)} orders")
    finally:
        session.close()

seed_data()
show_orders()
