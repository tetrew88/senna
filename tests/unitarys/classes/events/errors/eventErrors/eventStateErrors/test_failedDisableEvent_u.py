"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedDisableEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "failed disable event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable event error",
        "classDescription": "class contained all basic information/functinality of a failed disable event error"
    }
