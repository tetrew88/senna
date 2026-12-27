"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventActivated
    target = EventTarget()
    mothers = (EventStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateEvent",
        "event": "event activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event activated event",
        "classDescription": "class contained all basic information/functinality of an event activated event"
    }
