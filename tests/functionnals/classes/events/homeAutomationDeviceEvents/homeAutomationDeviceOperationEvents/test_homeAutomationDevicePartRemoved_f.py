"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDevicePartRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevicePartRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDevicePartRemoved
    target = HomeAutomationDeviceTarget()
