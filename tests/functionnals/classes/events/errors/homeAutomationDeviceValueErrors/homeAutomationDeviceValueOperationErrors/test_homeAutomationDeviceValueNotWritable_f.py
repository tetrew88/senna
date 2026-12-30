"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueOperationErrors.homeAutomationDeviceValueNotWritable import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueNotWritable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueNotWritable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueNotWritable
    target = HomeAutomationDeviceValueTarget()
