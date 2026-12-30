"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueStateError
    target = HomeAutomationDeviceValueTarget()
