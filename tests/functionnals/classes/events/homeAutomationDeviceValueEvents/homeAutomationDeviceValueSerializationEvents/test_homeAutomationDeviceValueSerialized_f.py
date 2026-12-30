"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueSerialized
    target = HomeAutomationDeviceValueTarget()
