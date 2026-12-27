"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRoutingError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventRoutingError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventRoutingError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventRoutingError
    target = EventTarget()
    mothers = (EventRoutingEvent, EventError)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "",
        "routingReason": "",
        "eventType": "eventRoutingError",
        "event": "event routing error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event routing error",
        "classDescription": "class contained all basic information/functinality of all event routing error of the core"
    }
