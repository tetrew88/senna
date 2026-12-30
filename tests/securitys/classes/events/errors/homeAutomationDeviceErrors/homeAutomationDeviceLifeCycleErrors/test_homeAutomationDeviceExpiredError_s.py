"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceExpiredError
    target = HomeAutomationDeviceTarget()
