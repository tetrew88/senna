"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueExpiredError
    target = HomeAutomationDeviceValueTarget()
