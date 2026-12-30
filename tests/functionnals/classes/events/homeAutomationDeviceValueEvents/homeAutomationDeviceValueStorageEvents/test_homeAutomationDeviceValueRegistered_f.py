"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStorageEvents.homeAutomationDeviceValueRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRegistered
    target = HomeAutomationDeviceValueTarget()
