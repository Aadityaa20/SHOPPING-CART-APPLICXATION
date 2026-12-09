
import unittest
import billing_app


class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        billing_app.cart.clear()

    # Test adding item
    def test_add_item(self):
        billing_app.add_item("Laptop", 50000, 1)
        self.assertIn("Laptop", billing_app.cart)

    # Test removing item
    def test_remove_item(self):
        billing_app.add_item("Mouse", 500, 2)
        billing_app.remove_item("Mouse")
        self.assertNotIn("Mouse", billing_app.cart)

    # Test total calculation
    def test_calculate_total(self):
        billing_app.add_item("Mouse", 500, 2)
        self.assertEqual(billing_app.calculate_total(), 1000)

    # Test discount above 1000
    def test_discount(self):
        self.assertEqual(billing_app.apply_discount(2000), 200)

    # Test no discount at 1000
    def test_no_discount(self):
        self.assertEqual(billing_app.apply_discount(1000), 0)

    # Test negative quantity
    def test_negative_quantity(self):
        billing_app.add_item("Mouse", 500, -2)
        self.assertNotIn("Mouse", billing_app.cart)


if __name__ == "__main__":
    unittest.main()
