"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRoutingEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventRoutingEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventRoutingEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventRoutingEvent
    target = EventTarget()
    mothers = (EventEvent,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "",
        "routingReason": "",
        "eventType": "eventRoutingEvent",
        "event": "event routing event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event routing event",
        "classDescription": "class contained all basic information/functinality of an event routing event"
    }
