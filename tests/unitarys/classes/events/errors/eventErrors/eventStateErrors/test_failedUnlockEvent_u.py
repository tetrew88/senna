"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedUnlockEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "failed unlock event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock event error",
        "classDescription": "class contained all basic information/functinality of a failed unlock event error"
    }
