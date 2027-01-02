"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessSerializationEvent
    target = PersonAccessTarget()
    mothers = (ClassSerializationEvent, PersonAccessEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAccessSerializationEvent",
        "event": "person access serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access serialization event",
        "classDescription": "class contained all basic information/functinality of a person access serialization event"
    }
