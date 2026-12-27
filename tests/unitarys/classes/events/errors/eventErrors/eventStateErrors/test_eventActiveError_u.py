"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventActiveError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "event active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event active error",
        "classDescription": "class contained all basic information/functinality of an event active error"
    }
