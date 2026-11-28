# pages/driver_page.py - what a driver sees after logging in

from pages.account_page import AccountPage
from pages.base_page import BasePage


class DriverMenu(BasePage):

    def build(self) -> None:
        # on this page self.app.user is always a Driver
        driver = self.app.user

        self.add_heading("Driver menu")
        self.add_text("Welcome, " + driver.name + ". You are driving " + driver.plate + ".")

        self.add_text("Accepting rides arrives in lesson 12.")
        self.add_button("My account", lambda: self.app.show_page(AccountPage))
        self.add_button("Log out", self.app.log_out)
