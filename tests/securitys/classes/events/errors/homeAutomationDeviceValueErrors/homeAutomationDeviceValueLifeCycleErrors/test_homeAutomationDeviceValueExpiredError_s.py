"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueExpiredError
    target = HomeAutomationDeviceValueTarget()
