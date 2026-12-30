"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTagRemoved
    target = HomeAutomationDeviceTarget()
