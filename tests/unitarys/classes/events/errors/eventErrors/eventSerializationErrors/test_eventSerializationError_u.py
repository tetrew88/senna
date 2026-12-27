"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventSerializationErrors.eventSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventSerializationError
    target = EventTarget()
    mothers = (ClassSerializationError, EventError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "eventSerializationError",
        "event": "event serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event serialization error",
        "classDescription": "class contained all basic information/functinality of all event serialization error of the core"
    }
