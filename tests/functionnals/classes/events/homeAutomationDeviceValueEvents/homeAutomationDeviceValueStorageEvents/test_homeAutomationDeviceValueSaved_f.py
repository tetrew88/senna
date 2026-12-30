"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueSaved
    target = HomeAutomationDeviceValueTarget()
