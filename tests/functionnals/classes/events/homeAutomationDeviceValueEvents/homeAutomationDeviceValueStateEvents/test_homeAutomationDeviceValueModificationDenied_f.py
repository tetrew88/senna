"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueStateEvents.homeAutomationDeviceValueModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueModificationDenied
    target = HomeAutomationDeviceValueTarget()
