"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLedStrip import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.rgbLightControllers.rgbLightController import RgbLightController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.ledStrip import LedStrip
from tests.commons.commonDeviceTests_u import *

class Test_rgbLedStrip_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the RgbLedStrip

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                is a rgb light
    """

    coreClass = RgbLedStrip
    mothers = (ControllableDevice, OnOffControllableDevice, LightController, RgbLightController, LedStrip,)
    valuesKeys = ["on", "brightness", "color"]
    role = HOME_AUTOMATION_ROLE_LIGHTING
    attributes = {"ledStripLength": (2.5, [-1, True, "1", None, float("nan"), float("inf")]), "ledStripLedCount": (150, [-1, True, 1.5, "1", None])}

    def test_is_a_rgb_light(self):
        assert self.instance.turn_on() == self.instance.set_brightness(100) == self.instance.set_color("#0000ff") == True
