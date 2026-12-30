"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceActiveError
    target = HomeAutomationDeviceTarget()
