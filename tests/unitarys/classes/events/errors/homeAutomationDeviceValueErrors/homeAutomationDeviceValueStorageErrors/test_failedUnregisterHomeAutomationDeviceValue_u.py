"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedUnregisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationDeviceValueStorageError",
        "event": "failed unregister home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed unregister home automation device value error"
    }
