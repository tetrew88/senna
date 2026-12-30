"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueDeserialized
    target = HomeAutomationDeviceValueTarget()
