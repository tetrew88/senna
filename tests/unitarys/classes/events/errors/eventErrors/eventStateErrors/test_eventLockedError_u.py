"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.eventLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventLockedError
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateError",
        "event": "event locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of event locked error",
        "classDescription": "class contained all basic information/functinality of an event locked error"
    }
