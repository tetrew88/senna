"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceInspected
    target = HomeAutomationDeviceTarget()
