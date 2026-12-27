"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedActivateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateEvent
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "failed activate event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate event error",
        "classDescription": "class contained all basic information/functinality of a failed activate event error"
    }
