"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceConformityChecked
    target = HomeAutomationDeviceTarget()
