"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueSerialized
    target = HomeAutomationDeviceValueTarget()
