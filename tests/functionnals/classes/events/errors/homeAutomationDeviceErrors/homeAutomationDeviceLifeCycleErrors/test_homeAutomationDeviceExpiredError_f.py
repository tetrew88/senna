"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceExpiredError
    target = HomeAutomationDeviceTarget()
