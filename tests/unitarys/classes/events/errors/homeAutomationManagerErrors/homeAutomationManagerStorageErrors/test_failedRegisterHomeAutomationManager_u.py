"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedRegisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationManagerStorageError",
        "event": "failed register home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed register home automation manager error"
    }