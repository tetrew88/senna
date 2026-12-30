"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceReachable
    target = HomeAutomationDeviceTarget()
