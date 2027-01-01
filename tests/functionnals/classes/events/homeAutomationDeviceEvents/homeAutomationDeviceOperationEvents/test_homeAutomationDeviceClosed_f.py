"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceClosed import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceClosed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceClosed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceClosed
    target = HomeAutomationDeviceTarget()
