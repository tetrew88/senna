"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedLockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockHomeAutomationManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockHomeAutomationManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockHomeAutomationManager
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed lock home automation manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock home automation manager error",
        "classDescription": "class contained all basic information/functinality of a failed lock home automation manager error"
    }