"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueAttributeNotConform
    target = HomeAutomationDeviceValueTarget()
