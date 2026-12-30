"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorAccessErrors.failedInspectHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedInspectMonitor, HomeAutomationDeviceMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationDeviceMonitorAccessError",
        "event": "failed inspect home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect home automation device monitor error"
    }
