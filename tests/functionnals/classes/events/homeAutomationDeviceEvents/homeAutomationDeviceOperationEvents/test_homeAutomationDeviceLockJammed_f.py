"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceOperationEvents.homeAutomationDeviceLockJammed import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceLockJammed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceLockJammed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceLockJammed
    target = HomeAutomationDeviceTarget()
