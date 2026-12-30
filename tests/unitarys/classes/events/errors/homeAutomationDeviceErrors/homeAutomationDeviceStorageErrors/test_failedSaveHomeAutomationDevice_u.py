"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedSaveHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceStorageError",
        "event": "failed save home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed save home automation device error"
    }
