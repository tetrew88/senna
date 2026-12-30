"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueNotWritable import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueNotWritable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueNotWritable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueNotWritable
    target = HomeAutomationDeviceValueTarget()
