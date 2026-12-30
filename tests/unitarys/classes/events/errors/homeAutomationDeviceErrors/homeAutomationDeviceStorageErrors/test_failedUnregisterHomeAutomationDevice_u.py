"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedUnregisterHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceStorageError",
        "event": "failed unregister home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed unregister home automation device error"
    }
