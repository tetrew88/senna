"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueOperationEvent
    target = HomeAutomationDeviceValueTarget()
