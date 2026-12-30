"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRequested_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRequested

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRequested
    target = HomeAutomationDeviceValueTarget()
