"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventStateChanged
    target = EventTarget()
    mothers = (EventStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "eventStateEvent",
        "event": "event state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event state changed event",
        "classDescription": "class contained all basic information/functinality of an event state changed event"
    }
