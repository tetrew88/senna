"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceDiffChecked
    target = HomeAutomationDeviceTarget()
