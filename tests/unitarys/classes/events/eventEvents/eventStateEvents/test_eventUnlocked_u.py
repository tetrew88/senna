"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUnlocked
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateEvent",
        "event": "event unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event unlocked event",
        "classDescription": "class contained all basic information/functinality of an event unlocked event"
    }
