"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeModState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeModState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeModState
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modStateError",
        "event": "failed change mod state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change mod state error",
        "classDescription": "class contained all basic information/functinality of a failed change mod state error"
    }
