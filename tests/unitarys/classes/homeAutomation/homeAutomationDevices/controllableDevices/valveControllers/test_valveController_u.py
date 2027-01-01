"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.valveControllers.valveController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_valveController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the ValveController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                open and close
                state events
    """

    coreClass = ValveController
    mothers = (ControllableDevice,)
    valuesKeys = ["valveOpen"]
    attributes = {"valveType": ("water", [1, None, "a\nb"])}

    def test_open_and_close(self):
        valve = self.coreClass(readOnly=False)
        assert valve.is_open() == False
        assert valve.open_valve() == True
        assert valve.is_open() == False
        valve.confirm_value("valveOpen", True)
        assert valve.is_open() == True
        assert valve.close_valve() == valve.confirm_value("valveOpen", False) == True
        assert valve.is_open() == False
        valve.remove_value("valveOpen")
        assert valve.open_valve() == valve.close_valve() == valve.is_open() == False

    def test_state_events(self):
        for key, oldContent, newContent, events in [("valveOpen", None, True, ["deviceOpened"]), ("valveOpen", True, False, ["deviceClosed"]), ("valveOpen", None, False, []), ("other", False, True, [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
