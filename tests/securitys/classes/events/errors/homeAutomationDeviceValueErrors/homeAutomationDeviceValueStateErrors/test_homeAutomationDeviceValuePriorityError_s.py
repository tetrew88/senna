"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValuePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValuePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValuePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValuePriorityError
    target = HomeAutomationDeviceValueTarget()
