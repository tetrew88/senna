"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueOperationEvent
    target = HomeAutomationDeviceValueTarget()
