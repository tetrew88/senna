"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventDispatched import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventDispatched_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventDispatched

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventDispatched
    target = EventTarget()
    mothers = (EventRoutingEvent,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "dispatch",
        "routingReason": "",
        "eventType": "eventRoutingEvent",
        "event": "event dispatched",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event dispatched event",
        "classDescription": "class contained all basic information/functinality of an event dispatched event"
    }
