"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceTurnedOff import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTurnedOff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTurnedOff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTurnedOff
    target = HomeAutomationDeviceTarget()
