"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTagRemoved
    target = HomeAutomationDeviceValueTarget()
