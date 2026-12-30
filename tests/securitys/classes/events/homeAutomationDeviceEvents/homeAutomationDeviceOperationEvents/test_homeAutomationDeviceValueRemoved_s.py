"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceValueRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRemoved
    target = HomeAutomationDeviceTarget()
