"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceHeatingStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceHeatingStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceHeatingStarted
    target = HomeAutomationDeviceTarget()
