"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceAttributeNotConform
    target = HomeAutomationDeviceTarget()
