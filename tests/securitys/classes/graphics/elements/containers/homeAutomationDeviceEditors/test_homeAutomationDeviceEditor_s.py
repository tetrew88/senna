"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_s import *

class Test_homeAutomationDeviceEditor_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceEditor

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                private informations never saved
                error of the program
    """

    coreClass = HomeAutomationDeviceEditor
    values = {"editorIsComplete": True, "cardTitle": "Lamp"}

    def test_private_informations(self):
        lamp = create_lamp()
        lamp.homeAutomationDeviceAddress = "address-secrete"
        self.instance.set_update_method(print)
        self.instance.show_device(lamp)
        text = str(self.instance.to_dict()) + str(self.instance)
        assert SECRET_CODE not in text
        assert "address-secrete" not in text

    def test_program_error(self):
        # an error in the program refuses the order, the window continues
        lamp = create_lamp()
        lamp.set_reachable()
        self.instance.set_request_method(lambda *values: 1 / 0)
        self.instance.set_place_method(lambda: 1 / 0)
        self.instance.show_device(lamp)
        line = self.instance.get_element(f"{lamp.uuid}:on")
        line.get_control().receive_change(True)
        assert line.get_own_element("state").displayText == DEVICE_EDITOR_TEXTS["refused"]
        assert [type(error) for error in self.receivedErrors] == [ZeroDivisionError, ZeroDivisionError]
        self.receivedErrors.clear()
