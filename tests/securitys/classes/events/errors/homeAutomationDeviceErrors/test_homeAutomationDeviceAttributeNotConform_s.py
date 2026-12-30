"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceAttributeNotConform
    target = HomeAutomationDeviceTarget()
