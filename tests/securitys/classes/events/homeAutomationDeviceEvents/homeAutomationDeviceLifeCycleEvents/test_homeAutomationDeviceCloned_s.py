"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceCloned
    target = HomeAutomationDeviceTarget()
