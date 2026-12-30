"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDeserialized
    target = HomeAutomationDeviceTarget()
