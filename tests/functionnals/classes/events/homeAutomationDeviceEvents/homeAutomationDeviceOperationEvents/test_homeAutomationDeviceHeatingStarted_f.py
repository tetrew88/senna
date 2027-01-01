"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceHeatingStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceHeatingStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceHeatingStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceHeatingStarted
    target = HomeAutomationDeviceTarget()
