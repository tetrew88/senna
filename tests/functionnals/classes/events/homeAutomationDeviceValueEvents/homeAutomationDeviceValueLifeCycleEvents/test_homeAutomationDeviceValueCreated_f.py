"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueLifeCycleEvents.homeAutomationDeviceValueCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceValueCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceValueCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceValueCreated
    target = HomeAutomationDeviceValueTarget()
