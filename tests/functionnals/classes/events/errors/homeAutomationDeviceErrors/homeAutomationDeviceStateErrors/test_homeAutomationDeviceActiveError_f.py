"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStateErrors.homeAutomationDeviceActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceActiveError
    target = HomeAutomationDeviceTarget()
