"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.failedLoadHomeAutomationDevice import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadHomeAutomationDevice_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadHomeAutomationDevice

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadHomeAutomationDevice
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "homeAutomationDeviceStorageError",
        "event": "failed load home automation device",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load home automation device error",
        "classDescription": "class contained all basic information/functinality of a failed load home automation device error"
    }
