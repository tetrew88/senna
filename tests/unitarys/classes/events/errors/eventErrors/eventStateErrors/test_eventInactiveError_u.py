"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventInactiveError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "event inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event inactive error",
        "classDescription": "class contained all basic information/functinality of an event inactive error"
    }
