"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceValueModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceValueModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceValueModificationDenied
    target = HomeAutomationDeviceValueTarget()
