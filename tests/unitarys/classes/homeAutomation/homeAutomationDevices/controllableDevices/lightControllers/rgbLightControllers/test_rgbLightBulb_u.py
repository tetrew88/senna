"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightBulb import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightController import RgbLightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import LightBulb
from tests.commons.commonDeviceTests_u import *

class Test_rgbLightBulb_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the RgbLightBulb

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                is a rgb light
    """

    coreClass = RgbLightBulb
    mothers = (ControllableDevice, OnOffControllableDevice, LightController, RgbLightController, LightBulb,)
    valuesKeys = ["on", "brightness", "color"]
    role = HOME_AUTOMATION_ROLE_LIGHTING
    attributes = {"lightBulbSocket": ("GU10", [1, None, "a\nb", " a"])}

    def test_is_a_rgb_light(self):
        assert self.instance.turn_on() == self.instance.set_brightness(100) == self.instance.set_color("#0000ff") == True
