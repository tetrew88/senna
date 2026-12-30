"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedSaveHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedSaveMonitor, HomeAutomationDeviceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceMonitorStorageError",
        "event": "failed save home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save home automation device monitor error"
    }
