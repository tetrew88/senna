"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventRouted import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventRouted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventRouted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventRouted
    target = EventTarget()
    mothers = (EventRoutingEvent,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "route",
        "routingReason": "",
        "eventType": "eventRoutingEvent",
        "event": "event routed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event routed event",
        "classDescription": "class contained all basic information/functinality of an event routed event"
    }
