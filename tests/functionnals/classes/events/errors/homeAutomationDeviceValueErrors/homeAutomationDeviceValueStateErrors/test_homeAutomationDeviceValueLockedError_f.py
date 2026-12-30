"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStateErrors.homeAutomationDeviceValueLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueLockedError
    target = HomeAutomationDeviceValueTarget()
