"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStorageEvents.homeAutomationDeviceRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceRegistered
    target = HomeAutomationDeviceTarget()
