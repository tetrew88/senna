"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorLifeCycleErrors.failedCreateHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedCreateMonitor, HomeAutomationDeviceMonitorLifeCycleError)
    defaultValues = {
        "eventType": "homeAutomationDeviceMonitorLifeCycleError",
        "event": "failed create home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create home automation device monitor error"
    }
