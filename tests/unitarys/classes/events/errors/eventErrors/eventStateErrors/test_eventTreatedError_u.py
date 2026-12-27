"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventTreatedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTreatedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTreatedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTreatedError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "event treated error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event treated error",
        "classDescription": "class contained all basic information/functinality of an event treated error"
    }
