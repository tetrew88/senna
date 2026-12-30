"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedSaveHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "homeAutomationDeviceValueStorageError",
        "event": "failed save home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed save home automation device value error"
    }
