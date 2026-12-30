"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.homeAutomationManagerStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerStorageError
    target = HomeAutomationManagerTarget()
    mothers = (ClassStorageError, HomeAutomationManagerError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "homeAutomationManagerStorageError",
        "event": "home automation manager storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of home automation manager storage error",
        "classDescription": "class contained all basic information/functinality of all home automation manager storage error of the core"
    }