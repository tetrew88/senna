"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueTagsEvent
    target = HomeAutomationDeviceValueTarget()
