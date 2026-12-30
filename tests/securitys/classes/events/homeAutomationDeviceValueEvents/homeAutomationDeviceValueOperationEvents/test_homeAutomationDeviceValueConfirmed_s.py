"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueConfirmed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueConfirmed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueConfirmed
    target = HomeAutomationDeviceValueTarget()
