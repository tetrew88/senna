"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModeState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeChildModeState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeChildModeState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeChildModeState
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "childModeStateError",
        "event": "failed change child mode state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change child mode state error",
        "classDescription": "class contained all basic information/functinality of a failed change child mode state error"
    }
