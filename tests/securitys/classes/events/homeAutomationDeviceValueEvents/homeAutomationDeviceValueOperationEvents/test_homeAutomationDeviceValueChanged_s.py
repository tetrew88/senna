"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueChanged
    target = HomeAutomationDeviceValueTarget()
