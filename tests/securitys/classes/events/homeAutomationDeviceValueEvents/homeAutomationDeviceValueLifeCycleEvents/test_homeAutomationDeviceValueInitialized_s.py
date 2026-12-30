"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueInitialized
    target = HomeAutomationDeviceValueTarget()
