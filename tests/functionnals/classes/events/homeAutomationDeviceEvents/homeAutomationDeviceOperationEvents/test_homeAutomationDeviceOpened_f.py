"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceOpened import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceOpened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceOpened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceOpened
    target = HomeAutomationDeviceTarget()
