"""extra import"""
import os
import unittest

"""core imports"""
from globalValues import NOTIFICATION_MANAGER
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.notifications.notificationManager import NotificationManager
from tests.commons.testHelpers.testScenarios import *

class Test_notificationScenarioAction_f(ScenariosTests, unittest.TestCase):
    """
        functional testing class of the NotificationScenarioAction

            heritage:
                ScenariosTests

            test scenarios:
                1. a motion is detected: the user is warned
                2. the battery of any device of the domicile is low: the user is warned, also after a restart
    """

    def create_managers(self, storage=None):
        """
            method used for link the devices, the scenarios and the notifications as a program does (return: ScenarioManager, NotificationManager)
        """
        manager = self.create_scenario_manager(storage)
        notificationManager = NotificationManager.create_computer_manager(os.path.join(self.directory, "notifications"))
        assert manager.add_program_manager(NOTIFICATION_MANAGER, notificationManager) == True
        self.deviceManager.on_event = manager.treat_event

        return manager, notificationManager

    def test_functional_motion(self):
        manager, notificationManager = self.create_managers()
        sensor = BinarySensor(homeAutomationDeviceName="motion", homeAutomationDevicePlaceId="corridor", readOnly=False)
        scenario = self.create_scenario("alarm", [ScenarioTool.create_notification_action("Mouvement détecté", "Dans le couloir", "warning")])
        assert scenario.add_trigger(DeviceScenarioTool.create_motion_trigger("place", "corridor")) == manager.add_scenario(scenario) == self.deviceManager.add_device(sensor) == True

        for isDetected in [True, False, True]:
            assert self.deviceManager.confirm_value(sensor.uuid, "detected", isDetected) == True
            assert manager.wait_scenario(scenario.uuid, 30) == True

        notification = notificationManager.get_unread_notifications("tetrew")[0]
        assert (notification.notificationTitle, notification.notificationSender, notification.notificationCount) == ("Mouvement détecté", "alarm", 2)

    def test_functional_low_battery(self):
        manager, notificationManager = self.create_managers(self.create_scenarios_storage())
        scenario = self.create_scenario("batteries", [ScenarioTool.create_notification_action("Pile faible", "private text")])
        assert scenario.add_trigger(DeviceScenarioTool.create_device_trigger("battery", 20, "domicile", comparison="lower")) == manager.add_scenario(scenario) == True
        assert all("private text" not in str(event) for event in self.scenariosEvents)

        manager, notificationManager = self.create_managers(self.create_scenarios_storage())
        sensor = HomeAutomationDevice(homeAutomationDeviceName="sensor", readOnly=False)
        assert sensor.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="battery", readOnly=False)) == self.deviceManager.add_device(sensor) == True

        for battery in [80, 15, 10]:
            assert self.deviceManager.confirm_value(sensor.uuid, "battery", battery) == True
            assert manager.wait_scenario(scenario.uuid, 30) == True

        assert [(notification.notificationTitle, notification.notificationCount) for notification in notificationManager.get_notifications()] == [("Pile faible", 1)]
