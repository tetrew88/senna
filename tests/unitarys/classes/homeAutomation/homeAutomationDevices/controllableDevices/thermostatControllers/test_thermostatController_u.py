"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_HEATING
from globalValues import THERMOSTAT_MODES
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_thermostatController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the ThermostatController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                temperature
                mode
                heating
                state events
    """

    coreClass = ThermostatController
    mothers = (ControllableDevice,)
    valuesKeys = ["wantedTemperature", "thermostatMode", "temperature", "heating"]
    role = HOME_AUTOMATION_ROLE_HEATING

    def test_temperature(self):
        thermostat = self.coreClass(readOnly=False)
        assert (thermostat.get_temperature(), thermostat.get_wanted_temperature()) == (None, None)
        assert thermostat.set_wanted_temperature(19.5) == True
        assert thermostat.get_wanted_temperature() is None
        thermostat.confirm_value("wantedTemperature", 19.5)
        thermostat.confirm_value("temperature", 18)
        assert (thermostat.get_temperature(), thermostat.get_wanted_temperature()) == (18, 19.5)
        for temperature in (4.9, 30.1, "20", True, None):
            assert thermostat.set_wanted_temperature(temperature) == False, temperature

        # the limits of the real device replace the ones of the class
        assert thermostat.get_value("wantedTemperature").set_limits(10, 35) == True
        assert (thermostat.set_wanted_temperature(33), thermostat.set_wanted_temperature(7)) == (True, False)

        thermostat.remove_value("temperature")
        thermostat.remove_value("wantedTemperature")
        assert (thermostat.get_temperature(), thermostat.get_wanted_temperature(), thermostat.set_wanted_temperature(20)) == (None, None, False)

    def test_mode(self):
        thermostat = self.coreClass(readOnly=False)
        assert thermostat.get_mode() is None
        for mode in THERMOSTAT_MODES:
            assert thermostat.set_mode(mode) == thermostat.confirm_value("thermostatMode", mode) == True
            assert thermostat.get_mode() == mode
        assert thermostat.set_mode("party") == thermostat.set_mode(None) == False
        thermostat.remove_value("thermostatMode")
        assert (thermostat.get_mode(), thermostat.set_mode("heat")) == (None, False)

    def test_heating(self):
        thermostat = self.coreClass(readOnly=False)
        assert thermostat.is_heating() == False
        thermostat.confirm_value("heating", True)
        assert thermostat.is_heating() == True
        # the thermostat decides, not the user
        assert thermostat.request_value("heating", False) == False

    def test_state_events(self):
        for key, oldContent, newContent, events in [("heating", None, True, ["heatingStarted"]), ("heating", True, False, ["heatingEnded"]), ("heating", None, False, []), ("temperature", 18, 19, [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
