"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemState
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStateError",
        "event": "failed change system state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system state error",
        "classDescription": "class contained all basic information/functinality of a failed change system state error"
    }
