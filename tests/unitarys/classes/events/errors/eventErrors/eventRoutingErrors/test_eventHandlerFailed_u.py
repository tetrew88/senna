"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventHandlerFailed import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventHandlerFailed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventHandlerFailed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventHandlerFailed
    target = EventTarget()
    mothers = (EventRoutingError,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "handle",
        "routingReason": "",
        "eventType": "eventRoutingError",
        "event": "event handler failed",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event handler failed error",
        "classDescription": "class contained all basic information/functinality of an event handler failed error"
    }
