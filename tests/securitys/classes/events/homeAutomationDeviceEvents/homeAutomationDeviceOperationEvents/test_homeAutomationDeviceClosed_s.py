"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceClosed import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceClosed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceClosed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceClosed
    target = HomeAutomationDeviceTarget()
