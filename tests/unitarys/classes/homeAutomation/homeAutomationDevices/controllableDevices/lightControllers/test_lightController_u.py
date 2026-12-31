"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_lightController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the LightController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                brightness
    """

    coreClass = LightController
    mothers = (ControllableDevice, OnOffControllableDevice,)
    valuesKeys = ["on", "brightness"]
    role = HOME_AUTOMATION_ROLE_LIGHTING

    def test_brightness(self):
        light = self.coreClass(readOnly=False)
        assert (light.has_brightness(), light.get_brightness()) == (True, None)
        assert light.set_brightness(30) == True
        assert light.get_brightness() is None
        light.confirm_value("brightness", 30)
        assert light.get_brightness() == 30
        for brightness in (-1, 101, "30", True, None):
            assert light.set_brightness(brightness) == False, brightness

        # light which is only turned on and turned off
        light.remove_value("brightness")
        assert (light.has_brightness(), light.get_brightness(), light.set_brightness(30), light.turn_on()) == (False, None, False, True)
