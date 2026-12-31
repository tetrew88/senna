"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.relay import Relay
from classes.monitors.placeMonitor import PlaceMonitor
from classes.scenarios.scenarioManager import ScenarioManager
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeScenarioTrigger_f(PlacesTests, unittest.TestCase):
    """
        functional testing class of the PlaceScenarioTrigger

            test list:
                1. heating: turned on when the living room becomes too cold, turned off when it is warm again
    """

    def test_functional_heating(self):
        domicileManager = self.create_manager()
        deviceManager = self.create_device_manager()
        # after a start of the program: the sensor did not answer yet
        sensor = self.create_measure_sensor("temperature", 18, self.room.placeId, isReachable=False)
        heating = Relay(homeAutomationDeviceName="heating", homeAutomationDeviceRole="heating", readOnly=False)
        assert deviceManager.add_device(sensor) == deviceManager.add_device(heating) == deviceManager.set_device_reachable(heating.uuid) == True

        scenarioManager = ScenarioManager(managerName="scenarios", readOnly=False)
        assert scenarioManager.add_program_manager(HOME_AUTOMATION_DEVICE_MANAGER, deviceManager) == scenarioManager.open(ElementStorage(readOnly=False)) == True
        # wanted at 20: turned on under 19, turned off over 21
        triggers = DeviceScenarioTool.create_place_gap_triggers(self.room.placeId, "temperature", 20)
        scenarios = []

        for name, comparison, state in [("too cold", "lower", True), ("warm", "higher", False)]:
            scenario = Scenario(scenarioName=name, scenarioActions=[DeviceScenarioTool.create_device_action("on", state, SCENARIO_TARGET_DEVICE, heating.uuid)],
                                scenarioTriggers=[triggers[comparison]], readOnly=False)
            assert scenarioManager.add_scenario(scenario) == True
            scenarios.append(scenario)

        monitor = PlaceMonitor(monitorName="places", readOnly=False)
        monitor.on_event = scenarioManager.treat_event
        assert monitor.set_domicile_manager(domicileManager) == monitor.set_device_manager(deviceManager) == monitor.check() == True
        assert [scenario.scenarioExecutionsCount for scenario in scenarios] == [0, 0]
        assert deviceManager.set_device_reachable(sensor.uuid) == True

        # None: the sensor only answers now, with 18
        for temperature, counts, state in [(None, [1, 0], True), (17, [1, 0], True), (19.5, [1, 0], True), (20.5, [1, 0], True), (21.5, [1, 1], False), (19.5, [1, 1], False), (18.5, [2, 1], True)]:
            if temperature is not None:
                assert deviceManager.confirm_value(sensor.uuid, "measure", temperature) == True
            assert monitor.check() == True
            assert [scenarioManager.wait_scenario(scenario.uuid, 30) for scenario in scenarios] == [True, True]
            assert [scenario.scenarioExecutionsCount for scenario in scenarios] == counts, temperature
            assert heating.get_value("on").homeAutomationDeviceValueRequested == state, temperature