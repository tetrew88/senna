"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceOperationErrors.homeAutomationDeviceAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceAlreadyExists
    target = HomeAutomationDeviceTarget()
