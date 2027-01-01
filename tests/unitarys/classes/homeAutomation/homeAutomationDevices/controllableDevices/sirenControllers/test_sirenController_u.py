"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_ALARM
from classes.homeAutomation.homeAutomationDevices.controllableDevices.sirenControllers.sirenController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_sirenController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the SirenController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                duration
                volume
    """

    coreClass = SirenController
    mothers = (ControllableDevice, OnOffControllableDevice,)
    valuesKeys = ["on", "volume"]
    role = HOME_AUTOMATION_ROLE_ALARM
    attributes = {"sirenMaximumDuration": (180.0, [-1, True, "1", None, float("nan"), float("inf")])}

    def test_duration(self):
        assert (self.instance.has_maximum_duration(), self.coreClass().has_maximum_duration()) == (True, False)
        self.instance.sirenMaximumDuration = 60
        assert type(self.instance.sirenMaximumDuration) is float

    def test_volume(self):
        siren = self.coreClass(readOnly=False)
        assert (siren.has_volume(), siren.get_volume()) == (True, None)
        assert siren.set_volume(80) == siren.confirm_value("volume", 80) == True
        assert siren.get_volume() == 80
        for volume in (-1, 101, "80", True, None):
            assert siren.set_volume(volume) == False, volume
        siren.remove_value("volume")
        assert (siren.has_volume(), siren.get_volume(), siren.set_volume(80), siren.turn_on()) == (False, None, False, True)
