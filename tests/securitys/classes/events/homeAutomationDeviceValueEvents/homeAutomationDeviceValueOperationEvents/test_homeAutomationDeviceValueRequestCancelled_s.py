"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequestCancelled import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueRequestCancelled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueRequestCancelled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueRequestCancelled
    target = HomeAutomationDeviceValueTarget()
