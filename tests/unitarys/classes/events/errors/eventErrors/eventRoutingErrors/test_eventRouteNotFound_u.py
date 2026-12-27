"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.eventRouteNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventRouteNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventRouteNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventRouteNotFound
    target = EventTarget()
    mothers = (EventRoutingError,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "route",
        "routingReason": "",
        "eventType": "eventRoutingError",
        "event": "event route not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of event route not found error",
        "classDescription": "class contained all basic information/functinality of an event route not found error"
    }
