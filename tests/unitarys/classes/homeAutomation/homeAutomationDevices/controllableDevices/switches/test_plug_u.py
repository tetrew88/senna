"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_SOCKET
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.plug import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.onOffControllableDevice import OnOffControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.switch import Switch
from tests.commons.commonDeviceTests_u import *

class Test_plug_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the Plug

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                consumption
    """

    coreClass = Plug
    mothers = (ControllableDevice, OnOffControllableDevice, Switch,)
    valuesKeys = ["on", "power", "energy"]
    role = HOME_AUTOMATION_ROLE_SOCKET

    def test_consumption(self):
        plug = self.coreClass(readOnly=False)
        assert (plug.has_measure(), plug.get_power(), plug.get_energy()) == (True, None, None)
        assert [plug.get_value(key).homeAutomationDeviceNumberValueUnit for key in ("power", "energy")] == ["W", "kWh"]
        assert plug.confirm_value("power", 850) == plug.confirm_value("energy", 1.2) == True
        assert (plug.get_power(), plug.get_energy()) == (850, 1.2)
        # the user does not choose a measure
        assert plug.request_value("power", 0) == False

        # plug which is only turned on and turned off
        plug.remove_value("power")
        assert (plug.has_measure(), plug.get_power()) == (True, None)
        plug.remove_value("energy")
        assert (plug.has_measure(), plug.get_energy(), plug.turn_on()) == (False, None, True)
