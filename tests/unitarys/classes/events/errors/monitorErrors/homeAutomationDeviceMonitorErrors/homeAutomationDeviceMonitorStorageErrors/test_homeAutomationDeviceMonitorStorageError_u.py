"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorStorageErrors.homeAutomationDeviceMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMonitorStorageError
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (MonitorStorageError, HomeAutomationDeviceMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceMonitorStorageError",
        "event": "home automation device monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device monitor storage error",
        "classDescription": "class contained all basic information/functinality of a home automation device monitor storage error"
    }
