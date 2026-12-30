"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueConfirmed import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueConfirmed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueConfirmed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueConfirmed
    target = HomeAutomationDeviceValueTarget()
