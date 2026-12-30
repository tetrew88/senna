"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueCloned
    target = HomeAutomationDeviceValueTarget()
