"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceErrors.homeAutomationDeviceStorageErrors.homeAutomationDeviceStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceStorageError
    target = HomeAutomationDeviceTarget()
    mothers = (ClassStorageError, HomeAutomationDeviceError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceStorageError",
        "event": "home automation device storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device storage error",
        "classDescription": "class contained all basic information/functinality of all home automation device storage error of the core"
    }
