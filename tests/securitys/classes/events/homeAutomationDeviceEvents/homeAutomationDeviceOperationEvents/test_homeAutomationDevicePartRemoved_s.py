"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDevicePartRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDevicePartRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDevicePartRemoved
    target = HomeAutomationDeviceTarget()
