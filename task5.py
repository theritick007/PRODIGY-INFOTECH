"""
Task-05: Web Scraping
Extract product information from an e-commerce website and store in CSV.
"""

import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class WebScraper:
    """Scrape product information from websites"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.products = []

    def scrape_products(self, url):
        """Scrape products from given URL"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # This is a generic scraper - adjust selectors based on target website
            # Example for common e-commerce sites
            products = soup.find_all(['div', 'article'], class_=lambda x: x and 'product' in x.lower())

            if not products:
                print("No products found. Try adjusting the selectors.")
                return False

            for product in products:
                try:
                    # Adjust these selectors based on the website structure
                    name_elem = product.find(['h2', 'h3', 'a'], class_=lambda x: x and 'name' in x.lower())
                    name = name_elem.text.strip() if name_elem else 'N/A'

                    price_elem = product.find(['span', 'div'], class_=lambda x: x and 'price' in x.lower())
                    price = price_elem.text.strip() if price_elem else 'N/A'

                    rating_elem = product.find(['span', 'div'], class_=lambda x: x and 'rating' in x.lower())
                    rating = rating_elem.text.strip() if rating_elem else 'N/A'

                    self.products.append({
                        'Name': name,
                        'Price': price,
                        'Rating': rating
                    })
                except Exception as e:
                    print(f"Error parsing product: {e}")
                    continue

            return True

        except requests.RequestException as e:
            print(f"Error fetching URL: {e}")
            return False

    def save_to_csv(self, filename='products.csv'):
        """Save scraped products to CSV file"""
        if not self.products:
            print("No products to save!")
            return

        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['Name', 'Price', 'Rating'])
                writer.writeheader()
                writer.writerows(self.products)

            print(f"✅ Saved {len(self.products)} products to {filename}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")

    def display_products(self):
        """Display scraped products"""
        if not self.products:
            print("No products scraped yet!")
            return

        print("\n" + "="*70)
        print("SCRAPED PRODUCTS")
        print("="*70)
        print(f"{'Name':<40} {'Price':<15} {'Rating':<10}")
        print("-"*70)

        for product in self.products:
            name = product['Name'][:37] + "..." if len(product['Name']) > 40 else product['Name']
            print(f"{name:<40} {product['Price']:<15} {product['Rating']:<10}")

        print("="*70)

def main():
    """Main program loop"""
    scraper = WebScraper()

    print("\n" + "="*50)
    print("    WEB SCRAPING TOOL")
    print("="*50)
    print("Note: This scraper requires beautifulsoup4 and requests libraries")
    print("Install with: pip install beautifulsoup4 requests")
    print("="*50)

    while True:
        print("\n1. Scrape website")
        print("2. View scraped products")
        print("3. Save to CSV")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            url = input("\nEnter website URL: ").strip()
            if url.startswith('http'):
                print("Scraping... (Note: adjust selectors in code for target website)")
                if scraper.scrape_products(url):
                    print(f"✅ Successfully scraped {len(scraper.products)} products!")
                else:
                    print("❌ Failed to scrape products")
            else:
                print("Invalid URL! Please enter a valid URL starting with http:// or https://")

        elif choice == '2':
            scraper.display_products()

        elif choice == '3':
            scraper.save_to_csv()

        elif choice == '4':
            print("Thank you for using Web Scraping Tool!")
            break

        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main()
