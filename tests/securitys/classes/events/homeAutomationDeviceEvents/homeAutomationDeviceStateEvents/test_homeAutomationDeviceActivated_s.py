"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceActivated
    target = HomeAutomationDeviceTarget()
