"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueRequestCancelled import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueRequestCancelled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueRequestCancelled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueRequestCancelled
    target = HomeAutomationDeviceValueTarget()
