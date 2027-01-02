"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.lockScreen import *
from tests.commons.commonElementTests_f import *

class Test_lockScreen_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the LockScreen

            heritage:
                CommonElementTests_f

            test scenarios (in addition to the inherited tests):
                a window is covered, then it comes back
    """

    coreClass = LockScreen
    values = {"lockUserName": "tetrew", "lockMessage": "locked", "lockTexts": {"password": "Password", "pin": "Pin", "unlock": "Unlock", "leave": "Leave", "usePassword": "Use password", "usePin": "Use pin"}, "lockHasPin": False}

    def test_functional_covered_window(self):
        window = GraphicElement.get_element_class("PagedWindow")(elementName="window", readOnly=False)
        window.add_page("home", "A")
        window.add_page_element("home", GraphicElement.get_element_class("TextInput")(elementName="field", readOnly=False))
        assert window.open() == True
        field = window.get_element("field").get_widget()
        screen = self.coreClass(elementName="screen", readOnly=False, **self.values)
        screen.set_blurred_widget(window.get_widget())
        assert (window.show_cover(screen), window.get_cover() is screen, field.isEnabled()) == (True, True, False)
        assert QtTool.get_widget_size(screen.get_widget()) == QtTool.get_widget_size(window.get_widget())
        assert window.get_visitor_page("home") == "screen"
        assert (window.hide_cover(), window.hide_cover(), window.get_cover(), field.isEnabled()) == (True, False, None, True)
        assert window.show_cover("bad") == False
        window.remove_widget()
