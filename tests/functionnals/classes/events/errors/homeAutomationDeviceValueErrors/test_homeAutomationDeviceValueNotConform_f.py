"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueNotConform
    target = HomeAutomationDeviceValueTarget()
