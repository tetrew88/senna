"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceNotConform
    target = HomeAutomationDeviceTarget()
