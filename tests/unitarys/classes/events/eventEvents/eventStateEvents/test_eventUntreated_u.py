"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUntreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUntreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUntreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUntreated
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventStateEvent",
        "event": "event untreated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event untreated event",
        "classDescription": "class contained all basic information/functinality of an event untreated event"
    }
