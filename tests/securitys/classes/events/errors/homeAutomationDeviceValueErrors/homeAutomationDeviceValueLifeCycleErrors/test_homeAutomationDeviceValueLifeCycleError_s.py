"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueLifeCycleError
    target = HomeAutomationDeviceValueTarget()
