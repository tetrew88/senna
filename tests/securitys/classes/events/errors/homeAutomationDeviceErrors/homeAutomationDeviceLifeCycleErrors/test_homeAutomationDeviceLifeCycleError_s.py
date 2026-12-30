"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLifeCycleError
    target = HomeAutomationDeviceTarget()
