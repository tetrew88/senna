"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedUnregisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "homeAutomationManagerStorageError",
        "event": "failed unregister home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed unregister home automation manager error"
    }