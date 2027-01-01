"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceLockJammed import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceLockJammed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceLockJammed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceLockJammed
    target = HomeAutomationDeviceTarget()
