"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueDeserialized
    target = HomeAutomationDeviceValueTarget()
