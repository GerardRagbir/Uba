# pages/customer_page.py - what a customer sees after logging in

from pages.account_page import AccountPage
from pages.base_page import BasePage


class CustomerMenu(BasePage):

    def build(self) -> None:
        # NOTICE: on this page self.app.user is always a Customer. The app
        # only sends customers here. So self.app.user.phone is safe to use
        # on this page, and would be an error on the driver's.
        customer = self.app.user

        self.add_heading("Customer menu")
        self.add_text("Welcome, " + customer.name + ". We will call you on " + customer.phone + ".")

        self.add_text("Booking a ride arrives in lesson 12.")
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)
