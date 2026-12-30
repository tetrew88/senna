"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueRequestNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRequestNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRequestNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRequestNotConform
    target = HomeAutomationDeviceValueTarget()
