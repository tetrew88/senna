"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueCreated
    target = HomeAutomationDeviceValueTarget()
