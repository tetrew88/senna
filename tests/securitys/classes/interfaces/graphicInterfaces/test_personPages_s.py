"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

class Test_personPages_s(HomeUsersTests, unittest.TestCase):
    """
        security testing class of the PersonPages

            heritage:
                HomeUsersTests

            test list:
                the right is checked at the last moment: an account which is not an administrator anymore changes nothing
    """

    def test_security_lost_right(self):
        home = self.open_home()
        self.create_admin()
        pages = home.get_person_pages()
        person = pages.get_person_manager().create_person("Léa")
        pages.show_person(person.uuid)
        home.get_element("person:firstName").receive_text("Other")
        home.is_manager_shown = lambda: False
        self.touch("personSave")
        self.wait_message(home.get_window().windowPage, "personFailed")
        assert pages.get_person_manager().get_person(person.uuid).personFirstName == ""
