"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedInitializeHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedInitializeMonitor, HomeAutomationDeviceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "failed initialize home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize home automation device monitor error"
    }
