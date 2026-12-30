"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueAttributeNotConform
    target = HomeAutomationDeviceValueTarget()
