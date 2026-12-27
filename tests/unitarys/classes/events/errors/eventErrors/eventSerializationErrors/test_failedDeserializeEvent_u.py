"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.failedDeserializeEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeEvent
    target = EventTarget()
    mothers = (EventSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationError",
        "event": "failed deserialize event",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize event error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize event error"
    }
