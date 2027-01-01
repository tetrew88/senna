"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceValueEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_s import *

class Test_homeAutomationDeviceValueEditor_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueEditor

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                secret never saved
                locked editor
    """

    coreClass = HomeAutomationDeviceValueEditor

    def test_secret_never_saved(self):
        self.instance.show_value(create_value(HomeAutomationDeviceTextValue, "code", SECRET_CODE, isSecret=True))
        self.instance.get_control().receive_text(SECRET_CODE)
        assert SECRET_CODE not in str(self.instance.to_dict()) + str(self.instance)
        self.instance.show_value(create_value(HomeAutomationDeviceTextValue, "code", SECRET_CODE, isSecret=True, isWritable=False))
        assert SECRET_CODE not in str(self.instance.to_dict())

    def test_locked_editor(self):
        editor = self.create(readOnly=True)
        assert editor.show_value(create_value(HomeAutomationDeviceBooleanValue, "on")) == False
        assert editor.get_elements() == {}
