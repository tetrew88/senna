"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceTagsEvent
    target = HomeAutomationDeviceTarget()
