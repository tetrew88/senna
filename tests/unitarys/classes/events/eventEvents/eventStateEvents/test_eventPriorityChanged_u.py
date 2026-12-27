"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventPriorityChanged
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "eventStateEvent",
        "event": "event priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event priority changed event",
        "classDescription": "class contained all basic information/functinality of an event priority changed event"
    }
