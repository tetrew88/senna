"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDisabled
    target = HomeAutomationDeviceTarget()
