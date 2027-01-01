"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceHeatingEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceHeatingEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceHeatingEnded
    target = HomeAutomationDeviceTarget()
