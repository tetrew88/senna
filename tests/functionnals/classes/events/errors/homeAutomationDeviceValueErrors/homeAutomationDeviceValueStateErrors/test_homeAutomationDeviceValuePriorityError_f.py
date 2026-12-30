"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValuePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValuePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValuePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValuePriorityError
    target = HomeAutomationDeviceValueTarget()
