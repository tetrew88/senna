"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedUnlockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed unlock home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed unlock home automation manager error"
    }