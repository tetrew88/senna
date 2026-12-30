"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTagAdded
    target = HomeAutomationDeviceValueTarget()
