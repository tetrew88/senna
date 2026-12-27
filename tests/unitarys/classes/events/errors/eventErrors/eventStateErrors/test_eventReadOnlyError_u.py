"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventReadOnlyError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "event read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event read only error",
        "classDescription": "class contained all basic information/functinality of an event read only error"
    }
