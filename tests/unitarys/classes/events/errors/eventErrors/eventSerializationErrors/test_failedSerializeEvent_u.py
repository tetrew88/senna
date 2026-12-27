"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedSerializeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeEvent
    target = EventTarget()
    mothers = (EventSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationError",
        "event": "failed serialize event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize event error",
        "classDescription": "class contained all basic information/functinality of a failed serialize event error"
    }
