"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueNotConform
    target = HomeAutomationDeviceValueTarget()
