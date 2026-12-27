"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventIgnored import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventIgnored_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventIgnored

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventIgnored
    target = EventTarget()
    mothers = (EventRoutingEvent,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "ignore",
        "routingReason": "",
        "eventType": "eventRoutingEvent",
        "event": "event ignored",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event ignored event",
        "classDescription": "class contained all basic information/functinality of an event ignored event"
    }
