"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueTagsEvent
    target = HomeAutomationDeviceValueTarget()
