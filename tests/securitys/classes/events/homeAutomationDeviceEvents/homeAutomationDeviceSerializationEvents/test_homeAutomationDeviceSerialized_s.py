"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceSerialized
    target = HomeAutomationDeviceTarget()
