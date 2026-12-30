"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedUnregisterHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUnregisterMonitor, HomeAutomationDeviceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceMonitorStorageError",
        "event": "failed unregister home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister home automation device monitor error"
    }
