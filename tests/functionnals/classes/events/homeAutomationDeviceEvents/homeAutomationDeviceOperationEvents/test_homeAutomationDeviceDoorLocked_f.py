"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceDoorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDoorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDoorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDoorLocked
    target = HomeAutomationDeviceTarget()
