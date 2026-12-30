"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAccessErrors.homeAutomationDeviceAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceAccessDenied
    target = HomeAutomationDeviceTarget()
