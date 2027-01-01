"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceHeatingEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceHeatingEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceHeatingEnded
    target = HomeAutomationDeviceTarget()
