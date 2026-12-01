# E4.2: Bakery package import and __all__ example

import bakery_store

bakery_store.showMenu()

from bakery_store.menu import menu

print("Chocolate Cake is available:", "Chocolate Cake" in menu)
