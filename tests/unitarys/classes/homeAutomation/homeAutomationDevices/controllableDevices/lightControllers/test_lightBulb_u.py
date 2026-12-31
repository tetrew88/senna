"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_LIGHTING
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightBulb import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lightControllers.lightController import LightController
from tests.commons.commonDeviceTests_u import *

class Test_lightBulb_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the LightBulb

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                is a light
    """

    coreClass = LightBulb
    mothers = (ControllableDevice, OnOffControllableDevice, LightController,)
    valuesKeys = ["on", "brightness"]
    role = HOME_AUTOMATION_ROLE_LIGHTING
    attributes = {"lightBulbSocket": ("E27", [1, None, "a\nb", " a"])}

    def test_is_a_light(self):
        assert self.instance.turn_on() == self.instance.set_brightness(100) == True
