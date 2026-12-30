"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.failedRegisterHomeAutomationDeviceValue import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHomeAutomationDeviceValue_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHomeAutomationDeviceValue

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHomeAutomationDeviceValue
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceValueStorageError",
        "event": "failed register home automation device value",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register home automation device value error",
        "classDescription": "class contained all basic information/functinality of a failed register home automation device value error"
    }
