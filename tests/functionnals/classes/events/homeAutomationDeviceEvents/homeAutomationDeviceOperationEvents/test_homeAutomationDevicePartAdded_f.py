"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDevicePartAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDevicePartAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDevicePartAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDevicePartAdded
    target = HomeAutomationDeviceTarget()
