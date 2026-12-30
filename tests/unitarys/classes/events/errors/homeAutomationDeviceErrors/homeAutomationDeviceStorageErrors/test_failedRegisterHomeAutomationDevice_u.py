"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedRegisterHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationDeviceStorageError",
        "event": "failed register home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed register home automation device error"
    }
