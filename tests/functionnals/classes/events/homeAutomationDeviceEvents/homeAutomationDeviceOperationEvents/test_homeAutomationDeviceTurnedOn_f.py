"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOn import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTurnedOn_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTurnedOn

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTurnedOn
    target = HomeAutomationDeviceTarget()
