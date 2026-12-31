"""extra import"""
import threading
import time
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.testHelpers.testDevices import *

class Test_scenario_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the Scenario

            test list:
                1. good night: the lamp goes down, then the door is closed, even if the lamp does not answer
                2. a scenario saved, then loaded after a restart, is launched
                3. a scenario is stopped by the user during its wait
                4. two threads launch the same scenario
    """

    def test_functional_good_night(self):
        manager = self.create_domicile()
        scenario = Scenario(scenarioName="good night", readOnly=False)

        for action in [DeviceScenarioTool.create_brightness_action(20, "place", "kitchen", actionName="lights"), ScenarioTool.create_wait_action(0.01), DeviceScenarioTool.create_device_action("open", False, "device", self.relay.uuid)]:
            assert scenario.add_action(action) == True

        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True
        assert self.get_events_names() == ["HomeAutomationDeviceValueRequested", "HomeAutomationDeviceValueRequested"]
        assert (self.lamp.get_value("brightness").homeAutomationDeviceValueRequested, self.relay.get_value("open").homeAutomationDeviceValueRequested) == (20, False)

        assert manager.set_device_unreachable(self.lamp.uuid) == True
        self.receivedEvents.clear()
        assert scenario.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == False
        assert self.get_events_names() == ["HomeAutomationDeviceNotReachable", "HomeAutomationDeviceValueRequested"]
        assert [(failure["actionName"], failure["targetUuid"], failure["reason"]) for failure in scenario.scenarioLastFailures] == [("lights", self.lamp.uuid, "deviceNotReachable")]

    def test_functional_restart(self):
        manager = self.create_domicile()
        storage = self.create_file_storage()
        scenario = Scenario(scenarioName="evening", scenarioActions=[DeviceScenarioTool.create_brightness_action(50, "domicile")], readOnly=False)
        assert storage.save_element(ScenarioTool.get_scenario_record(scenario)) == True

        loaded = ScenarioTool.build_scenario(self.create_file_storage().read_elements()[0])
        assert loaded == scenario
        assert loaded.run({HOME_AUTOMATION_DEVICE_MANAGER: manager}) == True
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested == 50

    def test_functional_stop(self):
        manager = self.create_domicile()
        launched = Scenario(scenarioActions=[ScenarioTool.create_wait_action(60), DeviceScenarioTool.create_brightness_action(0, "domicile")], readOnly=False)
        scenario = Scenario(scenarioActions=[ScenarioTool.create_launch_action(launched.uuid), DeviceScenarioTool.create_brightness_action(0, "domicile")], readOnly=False)
        thread = threading.Thread(target=scenario.run, args=(manager, [launched]), daemon=True)
        thread.start()

        # the launched scenario is waiting
        deadline = time.monotonic() + 10
        while launched.scenarioState != "running" and time.monotonic() < deadline:
            time.sleep(0.01)

        assert scenario.stop() == True
        thread.join(10)
        assert (thread.is_alive(), scenario.scenarioState, launched.scenarioState) == (False, "stopped", "stopped")
        assert self.lamp.get_value("brightness").homeAutomationDeviceValueRequested is None

    def test_functional_two_threads(self):
        scenario = Scenario(scenarioActions=[ScenarioTool.create_wait_action(0.5)], readOnly=False)
        answers = []
        threads = [threading.Thread(target=lambda: answers.append(scenario.run())) for number in range(5)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(10)

        assert sorted(answers) == [False, False, False, False, True]
        assert scenario.scenarioExecutionsCount == 1