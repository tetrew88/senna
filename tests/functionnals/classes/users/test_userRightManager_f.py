"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenarioActions.deviceScenarioAction import DeviceScenarioAction
from classes.scenarios.scenarioActions.launchScenarioAction import LaunchScenarioAction
from classes.users.invited import Invited
from classes.users.superUser import SuperUser
from classes.users.userRightManager import *
from tests.commons.testHelpers.testScenarios import *

class Test_userRightManager_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the UserRightManager

            heritage:
                ScenariosTests

            attributes:
                rights: class to test
                manager: manager of the scenarios
                guest, resident: users

            test list:
                guest who controls the lights but not the door
                scenario which opens the door
                scenario written by a guest
    """

    def setUp(self):
        ScenariosTests.setUp(self)
        self.rights = UserRightManager(readOnly=False)
        self.manager = self.create_scenario_manager()
        self.guest = Invited(userName="lea", readOnly=False)
        self.resident = SuperUser(userName="tetrew")

    def request(self, user, device, key: str, content):
        """
            method used for give an order to a device for a user, as the program of the house does
        """
        return self.rights.execute(user, [self.deviceManager.get_control_right(device.uuid)], self.deviceManager.request_value, device.uuid, key, content)

    def test_scenario_guest(self):
        assert self.request(self.guest, self.lamp, "brightness", 20) == True
        assert self.request(self.guest, self.relay, "open", True) == False
        assert self.relay.get_value("open").is_waiting() == False
        assert self.request(self.resident, self.relay, "open", True) == True

        # removed from the domicile: nobody can control it
        assert self.deviceManager.remove_device(self.lamp.uuid) == True
        assert self.request(self.resident, self.lamp, "brightness", 20) == False

    def test_scenario_launch(self):
        opening = self.create_scenario("opening", [DeviceScenarioAction(deviceScenarioActionTargetId=self.relay.uuid, deviceScenarioActionValueKey="open")])
        welcome = self.create_scenario("welcome", [LaunchScenarioAction(launchScenarioActionScenarioId=opening.uuid)])
        assert self.manager.add_scenario(opening) == self.manager.add_scenario(welcome) == True

        # the right of launching is not enough: the scenario opens the door through another one
        assert self.guest.set_right("launchScenarios", "allowed") == True
        assert self.manager.get_launch_rights(welcome.uuid) == ["launchScenarios", "openDoors"]
        assert self.rights.execute(self.guest, self.manager.get_launch_rights(welcome.uuid), self.manager.run_scenario, welcome.uuid) == False
        assert self.rights.execute(self.resident, self.manager.get_launch_rights(welcome.uuid), self.manager.run_scenario, welcome.uuid) == True
        assert self.manager.wait_scenario(welcome.uuid, 30) == True

    def test_scenario_writing(self):
        scenario = self.create_scenario("morning", [])
        assert self.manager.add_scenario(scenario) == True
        assert self.guest.set_right("manageScenarios", "allowed") == True

        for target, key, isAllowed in [(self.lamp, "brightness", True), (self.relay, "open", False)]:
            action = DeviceScenarioAction(deviceScenarioActionTargetId=target.uuid, deviceScenarioActionValueKey=key)
            assert self.rights.execute(self.guest, self.manager.get_writing_rights([action]), self.manager.add_action, scenario.uuid, action) == isAllowed
