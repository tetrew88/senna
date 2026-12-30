"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDeserialized
    target = HomeAutomationDeviceTarget()
