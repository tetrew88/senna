"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUntreatedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUntreatedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUntreatedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUntreatedError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "event untreated error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event untreated error",
        "classDescription": "class contained all basic information/functinality of an event untreated error"
    }
