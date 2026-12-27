"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventStateEvent
    target = EventTarget()
    mothers = (ClassStateEvent, EventEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventStateEvent",
        "event": "event state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event state event",
        "classDescription": "class contained all basic information/functinality of an event state event"
    }
