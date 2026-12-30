"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueConformityChecked
    target = HomeAutomationDeviceValueTarget()
