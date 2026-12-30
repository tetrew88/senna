"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOff import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTurnedOff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTurnedOff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTurnedOff
    target = HomeAutomationDeviceTarget()
