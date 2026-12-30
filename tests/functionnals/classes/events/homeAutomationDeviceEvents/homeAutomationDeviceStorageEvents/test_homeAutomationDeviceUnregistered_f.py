"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceUnregistered
    target = HomeAutomationDeviceTarget()
