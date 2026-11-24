import random
from run import app
from extension import db
# Replace with your actual app and db imports
from app.models.user import Product  # Replace with your Product model import

def generate_fake_products(total=1_000_000, batch_size=50_000):
    categories = ["Electronics", "Clothing", "Books", "Home", "Sports", "Toys", "Beauty", "Grocery"]
    adjectives = ["Pro", "Ultra", "Mini", "Smart", "Eco", "Classic", "Max", "Lite", "Super", "Prime"]
    nouns = ["Watch", "Laptop", "Shoes", "Chair", "Camera", "Bottle", "Backpack", "Headphones", "Lamp", "Keyboard"]

    with app.app_context():
        for start in range(0, total, batch_size):
            end = min(start + batch_size, total)
            batch = [
                {
                    "name": f"{random.choice(adjectives)} {random.choice(nouns)} #{i}",
                    "price": random.randint(100, 100000),  # e.g., price in cents or whole units
                    "category": random.choice(categories),
                }
                for i in range(start + 1, end + 1)
            ]
            
            # bulk_insert_mappings bypasses ORM object overhead for maximum speed
            db.session.bulk_insert_mappings(Product, batch)
            db.session.commit()
            print(f"Inserted {end:,} / {total:,} products...")

if __name__ == "__main__":
    generate_fake_products()