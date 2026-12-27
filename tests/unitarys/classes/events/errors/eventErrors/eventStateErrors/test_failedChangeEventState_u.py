"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedChangeEventState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEventState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEventState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEventState
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventStateError",
        "event": "failed change event state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change event state error",
        "classDescription": "class contained all basic information/functinality of a failed change event state error"
    }
