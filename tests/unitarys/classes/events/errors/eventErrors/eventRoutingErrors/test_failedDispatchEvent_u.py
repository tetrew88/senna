"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventRoutingErrors.failedDispatchEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDispatchEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDispatchEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDispatchEvent
    target = EventTarget()
    mothers = (EventRoutingError,)
    defaultValues = {
        "busName": "",
        "handlerName": "",
        "routingAction": "dispatch",
        "routingReason": "",
        "eventType": "eventRoutingError",
        "event": "failed dispatch event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed dispatch event error",
        "classDescription": "class contained all basic information/functinality of a failed dispatch event error"
    }
