"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOpened import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceOpened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceOpened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceOpened
    target = HomeAutomationDeviceTarget()
