"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueUpdated
    target = HomeAutomationDeviceValueTarget()
