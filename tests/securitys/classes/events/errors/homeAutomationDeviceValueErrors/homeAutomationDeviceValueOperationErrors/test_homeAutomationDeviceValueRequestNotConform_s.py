"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRequestNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRequestNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRequestNotConform
    target = HomeAutomationDeviceValueTarget()
