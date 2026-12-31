"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from tests.commons.commonDeviceTests_u import *

class Test_rgbLightController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the RgbLightController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                color
    """

    coreClass = RgbLightController
    mothers = (ControllableDevice, OnOffControllableDevice, LightController,)
    valuesKeys = ["on", "brightness", "color"]
    role = HOME_AUTOMATION_ROLE_LIGHTING

    def test_color(self):
        light = self.coreClass(readOnly=False)
        assert light.get_color() is None
        assert light.set_color("#ff8800") == True
        assert light.get_color() is None
        light.confirm_value("color", "#ff8800")
        assert light.get_color() == "#ff8800"
        for color in ("orange", "#ff88", 1, None):
            assert light.set_color(color) == False, color

        light.remove_value("color")
        assert (light.get_color(), light.set_color("#ff8800")) == (None, False)
