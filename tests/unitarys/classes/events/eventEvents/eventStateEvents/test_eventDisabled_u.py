"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventDisabled
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateEvent",
        "event": "event disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event disabled event",
        "classDescription": "class contained all basic information/functinality of an event disabled event"
    }
