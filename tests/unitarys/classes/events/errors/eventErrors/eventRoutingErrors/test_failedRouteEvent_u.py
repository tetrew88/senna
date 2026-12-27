"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedRouteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRouteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRouteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRouteEvent
    target = EventTarget()
    mothers = (EventRoutingError,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "route",
        "routingReason": "",
        "eventType": "eventRoutingError",
        "event": "failed route event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed route event error",
        "classDescription": "class contained all basic information/functinality of a failed route event error"
    }
