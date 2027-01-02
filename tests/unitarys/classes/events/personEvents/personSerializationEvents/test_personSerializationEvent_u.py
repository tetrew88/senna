"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonSerializationEvent
    target = PersonTarget()
    mothers = (ClassSerializationEvent, PersonEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationEvent",
        "event": "person serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person serialization event",
        "classDescription": "class contained all basic information/functinality of a person serialization event"
    }
