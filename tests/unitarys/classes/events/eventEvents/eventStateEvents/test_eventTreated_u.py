"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventTreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventTreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventTreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventTreated
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "processed",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateEvent",
        "event": "event treated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event treated event",
        "classDescription": "class contained all basic information/functinality of an event treated event"
    }
