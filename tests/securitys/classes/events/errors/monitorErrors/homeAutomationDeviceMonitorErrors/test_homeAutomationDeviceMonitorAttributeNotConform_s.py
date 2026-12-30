"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationDeviceMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationDeviceMonitorAttributeNotConform
    target = HomeAutomationDeviceMonitorTarget()
