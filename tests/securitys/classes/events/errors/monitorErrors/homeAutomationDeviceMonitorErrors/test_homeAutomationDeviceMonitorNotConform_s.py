"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorNotConform
    target = HomeAutomationDeviceMonitorTarget()
