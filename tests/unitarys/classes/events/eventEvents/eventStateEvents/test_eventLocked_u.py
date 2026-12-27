"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventLocked
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateEvent",
        "event": "event locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event locked event",
        "classDescription": "class contained all basic information/functinality of an event locked event"
    }
