"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceLifeCycleEvents.homeAutomationDeviceCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceCreated
    target = HomeAutomationDeviceTarget()
