"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceAccessEvents.homeAutomationDeviceInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceInspected
    target = HomeAutomationDeviceTarget()
