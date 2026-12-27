"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventStateError
    target = EventTarget()
    mothers = (ClassStateError, EventError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventStateError",
        "event": "event state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event state error",
        "classDescription": "class contained all basic information/functinality of all event state error of the core"
    }
