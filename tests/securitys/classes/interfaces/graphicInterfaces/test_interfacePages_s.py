"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.interfacePages import *
from tests.commons.testHelpers.testHome import *

class Test_interfacePages_s(HomeTests, unittest.TestCase):
    """
        security testing class of the InterfacePages

            heritage:
                HomeTests

            test list:
                the page of a system needs its right
    """

    def test_page_of_a_system(self):
        class LightPages(InterfacePages):
            def get_page_methods(self):
                return {"lights": self.create_lights_page}

            def create_lights_page(self):
                form = self.create_form("lightsCard", "Lampes")
                self.add_text_field(form, "lampName", "Nom", "Salon")
                self.get_application().get_window().add_page_element("lights", form)

        home = self.home
        pages = LightPages(readOnly=False)
        assert pages.start(home) == True
        groups = home.get_pages_groups()
        home.get_pages_groups = lambda: [*groups, pages]
        createWindow = home.create_window

        def create_window():
            window = createWindow()
            window.add_page("lights", "L")

            return window

        home.create_window = create_window
        home.is_allowed = lambda rightName: rightName != "controlLights"
        home.get_pages_rights = lambda: {"lights": ["controlLights"]}
        self.open_home()
        home.show_page("lights")
        assert (home.get_window().windowPage, home.get_element("lampName")) == ("home", None)
