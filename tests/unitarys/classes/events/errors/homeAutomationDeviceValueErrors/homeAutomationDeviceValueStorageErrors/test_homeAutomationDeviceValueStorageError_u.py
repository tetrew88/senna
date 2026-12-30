"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationDeviceValueErrors.homeAutomationDeviceValueStorageErrors.homeAutomationDeviceValueStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueStorageError
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassStorageError, HomeAutomationDeviceValueError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationDeviceValueStorageError",
        "event": "home automation device value storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation device value storage error",
        "classDescription": "class contained all basic information/functinality of all home automation device value storage error of the core"
    }
