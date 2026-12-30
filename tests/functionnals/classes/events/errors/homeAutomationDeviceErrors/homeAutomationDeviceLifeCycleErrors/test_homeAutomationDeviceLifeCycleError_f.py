"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceLifeCycleErrors.homeAutomationDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLifeCycleError
    target = HomeAutomationDeviceTarget()
