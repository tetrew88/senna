"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventPriorityError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "eventStateError",
        "event": "event priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event priority error",
        "classDescription": "class contained all basic information/functinality of an event priority error"
    }
