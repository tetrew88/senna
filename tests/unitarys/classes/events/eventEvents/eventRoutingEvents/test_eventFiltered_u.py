"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventRoutingEvents.eventFiltered import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventFiltered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventFiltered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventFiltered
    target = EventTarget()
    mothers = (EventRoutingEvent,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "filter",
        "routingReason": "",
        "eventType": "eventRoutingEvent",
        "event": "event filtered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event filtered event",
        "classDescription": "class contained all basic information/functinality of an event filtered event"
    }
