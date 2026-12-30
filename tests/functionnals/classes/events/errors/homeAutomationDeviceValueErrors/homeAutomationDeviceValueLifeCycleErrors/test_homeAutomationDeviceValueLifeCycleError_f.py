"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueLifeCycleErrors.homeAutomationDeviceValueLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueLifeCycleError
    target = HomeAutomationDeviceValueTarget()
