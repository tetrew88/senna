"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUnlockedError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "event unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event unlocked error",
        "classDescription": "class contained all basic information/functinality of an event unlocked error"
    }
