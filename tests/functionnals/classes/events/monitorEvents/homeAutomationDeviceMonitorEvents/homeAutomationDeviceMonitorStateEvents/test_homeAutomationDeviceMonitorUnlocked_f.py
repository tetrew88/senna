"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.homeAutomationDeviceMonitorEvents.homeAutomationDeviceMonitorStateEvents.homeAutomationDeviceMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceMonitorUnlocked
    target = HomeAutomationDeviceMonitorTarget()
