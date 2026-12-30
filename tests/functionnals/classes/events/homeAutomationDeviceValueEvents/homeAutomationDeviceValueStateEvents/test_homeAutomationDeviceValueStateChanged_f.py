"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueStateChanged
    target = HomeAutomationDeviceValueTarget()
