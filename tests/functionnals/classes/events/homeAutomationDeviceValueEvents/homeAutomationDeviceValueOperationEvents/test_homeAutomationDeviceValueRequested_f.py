"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequested import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRequested_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRequested

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRequested
    target = HomeAutomationDeviceValueTarget()
