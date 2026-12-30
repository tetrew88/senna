"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTagAdded
    target = HomeAutomationDeviceTarget()
