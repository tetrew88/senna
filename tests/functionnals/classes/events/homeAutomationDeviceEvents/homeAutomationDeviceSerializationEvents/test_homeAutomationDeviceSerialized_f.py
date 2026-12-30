"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceSerializationEvents.homeAutomationDeviceSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceSerialized
    target = HomeAutomationDeviceTarget()
