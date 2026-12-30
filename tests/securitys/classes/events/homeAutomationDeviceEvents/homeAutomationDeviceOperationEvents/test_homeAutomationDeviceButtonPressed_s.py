"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceButtonPressed import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceButtonPressed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceButtonPressed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceButtonPressed
    target = HomeAutomationDeviceTarget()
