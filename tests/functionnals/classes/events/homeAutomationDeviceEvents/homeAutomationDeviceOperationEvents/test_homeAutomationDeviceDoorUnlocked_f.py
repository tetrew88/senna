"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDoorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDoorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDoorUnlocked
    target = HomeAutomationDeviceTarget()
