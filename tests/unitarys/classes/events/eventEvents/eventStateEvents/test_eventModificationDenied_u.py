"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventModificationDenied
    target = EventTarget()
    mothers = (EventStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "eventStateEvent",
        "event": "event modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of event modification denied event",
        "classDescription": "class contained all basic information/functinality of an event modification denied event"
    }
