"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceAlreadyExists
    target = HomeAutomationDeviceTarget()
