"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceExpired
    target = HomeAutomationDeviceTarget()
