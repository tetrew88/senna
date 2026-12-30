"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedLoadHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationDeviceValueStorageError",
        "event": "failed load home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed load home automation device value error"
    }
