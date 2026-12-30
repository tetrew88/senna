"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceStateEvents.homeAutomationDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceModificationDenied
    target = HomeAutomationDeviceTarget()
