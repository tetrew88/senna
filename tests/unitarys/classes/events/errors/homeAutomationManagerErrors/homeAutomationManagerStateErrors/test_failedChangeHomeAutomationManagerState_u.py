"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedChangeHomeAutomationManagerState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeHomeAutomationManagerState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeHomeAutomationManagerState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeHomeAutomationManagerState
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "homeAutomationManagerStateError",
        "event": "failed change home automation manager state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change home automation manager state error",
        "classDescription": "class contained all basic information/functinality of a failed change home automation manager state error"
    }