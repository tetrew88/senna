"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceModificationDenied
    target = HomeAutomationDeviceTarget()
