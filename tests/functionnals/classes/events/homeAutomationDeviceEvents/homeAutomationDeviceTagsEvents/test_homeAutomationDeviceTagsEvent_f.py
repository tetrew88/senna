"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceTagsEvent
    target = HomeAutomationDeviceTarget()
