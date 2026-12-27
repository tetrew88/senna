"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedLockEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "failed lock event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock event error",
        "classDescription": "class contained all basic information/functinality of a failed lock event error"
    }
