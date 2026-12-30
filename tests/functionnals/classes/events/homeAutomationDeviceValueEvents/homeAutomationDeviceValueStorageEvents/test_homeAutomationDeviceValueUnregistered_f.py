"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueUnregistered
    target = HomeAutomationDeviceValueTarget()
