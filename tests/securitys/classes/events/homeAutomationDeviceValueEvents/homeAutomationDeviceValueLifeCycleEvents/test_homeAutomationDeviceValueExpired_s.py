"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueExpired
    target = HomeAutomationDeviceValueTarget()
