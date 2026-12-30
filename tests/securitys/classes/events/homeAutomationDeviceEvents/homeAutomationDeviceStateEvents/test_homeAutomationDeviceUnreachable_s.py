"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceUnreachable
    target = HomeAutomationDeviceTarget()
