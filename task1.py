import psycopg2

def get_conn():
    return psycopg2.connect(
        dbname="your_db",
        user="postgres",
        password="your_password",
        host="localhost"
    )

# 1. Setup - accounts table
def setup():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("DROP TABLE IF EXISTS accounts")
            cur.execute("""
                CREATE TABLE accounts (
                    id SERIAL PRIMARY KEY,
                    name TEXT,
                    balance NUMERIC
                )
            """)
            cur.execute("INSERT INTO accounts (name, balance) VALUES ('Arun', 10000), ('Priya', 5000)")
        conn.commit()
    print("Setup done: Arun 10000, Priya 5000")

# 2. Main Transfer Function - Context Manager thaan key!
def transfer(from_id, to_id, amount, fail_after_debit=False):
    with get_conn() as conn:  # Ithu thaan context manager
        try:
            with conn.cursor() as cur:
                # Check balance
                cur.execute("SELECT balance FROM accounts WHERE id = %s", (from_id,))
                balance = cur.fetchone()[0]

                if balance < amount:
                    print("Insufficient balance -> Transfer rejected")
                    return

                # Debit
                cur.execute("UPDATE accounts SET balance = balance - %s WHERE id = %s", (amount, from_id))

                # Failure ah force pannurom - test ku
                if fail_after_debit:
                    raise Exception("Simulated failure!")

                # Credit
                cur.execute("UPDATE accounts SET balance = balance + %s WHERE id = %s", (amount, to_id))

            conn.commit()  # Rendume success na mattum COMMIT
            print(f"Transfer {amount} success!")

        except Exception as e:
            conn.rollback()  # Edhavadhu fail na full ah ROLLBACK
            print(f"Simulated failure -> rolled back: {e}")

def show_balances():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT name, balance FROM accounts ORDER BY id")
            for name, bal in cur.fetchall():
                print(f"{name} {int(bal)}")

# Run pannu
setup()
print("\n--- Transfer 2000 Arun -> Priya ---")
transfer(1, 2, 2000)
print("After transfer:")
show_balances()  # Arun 8000, Priya 7000 varanum

print("\n--- Force Failure Test ---")
transfer(1, 2, 1000, fail_after_debit=True)
print("After failure:")
show_balances()  # Thirumba Arun 8000, Priya 7000 thaan varanum!

print("\n--- Insufficient Test ---")
transfer(1, 2, 100000)  # Arun kita 100000 illa
show_balances()
