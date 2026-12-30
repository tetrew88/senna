"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueActivated
    target = HomeAutomationDeviceValueTarget()
