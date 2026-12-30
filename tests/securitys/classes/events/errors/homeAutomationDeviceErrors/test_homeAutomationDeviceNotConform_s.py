"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceNotConform
    target = HomeAutomationDeviceTarget()
