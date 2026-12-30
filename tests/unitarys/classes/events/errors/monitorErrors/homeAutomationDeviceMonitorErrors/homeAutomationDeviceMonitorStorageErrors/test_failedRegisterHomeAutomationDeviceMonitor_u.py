"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.failedRegisterHomeAutomationDeviceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHomeAutomationDeviceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHomeAutomationDeviceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHomeAutomationDeviceMonitor
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedRegisterMonitor, HomeAutomationDeviceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceMonitorStorageError",
        "event": "failed register home automation device monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register home automation device monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register home automation device monitor error"
    }
