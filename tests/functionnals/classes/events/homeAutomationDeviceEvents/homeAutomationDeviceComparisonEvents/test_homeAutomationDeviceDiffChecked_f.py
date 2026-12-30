"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationDeviceDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationDeviceDiffChecked
    target = HomeAutomationDeviceTarget()
