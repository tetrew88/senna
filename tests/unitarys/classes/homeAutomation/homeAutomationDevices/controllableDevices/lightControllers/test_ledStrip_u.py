"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.ledStrip import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from tests.commons.commonDeviceTests_u import *

class Test_ledStrip_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the LedStrip

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                is a light
    """

    coreClass = LedStrip
    mothers = (ControllableDevice, OnOffControllableDevice, LightController,)
    valuesKeys = ["on", "brightness"]
    role = HOME_AUTOMATION_ROLE_LIGHTING
    attributes = {"ledStripLength": (2.5, [-1, True, "1", None, float("nan"), float("inf")]), "ledStripLedCount": (150, [-1, True, 1.5, "1", None])}

    def test_is_a_light(self):
        assert self.instance.turn_on() == self.instance.set_brightness(100) == True
        self.instance.ledStripLength = 3
        assert type(self.instance.ledStripLength) is float
