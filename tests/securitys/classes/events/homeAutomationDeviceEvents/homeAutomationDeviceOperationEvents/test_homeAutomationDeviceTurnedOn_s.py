"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOn import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTurnedOn_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTurnedOn

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTurnedOn
    target = HomeAutomationDeviceTarget()
