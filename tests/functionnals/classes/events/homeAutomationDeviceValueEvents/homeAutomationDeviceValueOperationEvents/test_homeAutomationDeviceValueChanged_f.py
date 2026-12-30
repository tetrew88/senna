"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueChanged
    target = HomeAutomationDeviceValueTarget()
