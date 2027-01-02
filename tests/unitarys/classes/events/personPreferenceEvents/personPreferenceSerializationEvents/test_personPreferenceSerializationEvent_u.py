"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceSerializationEvent
    target = PersonPreferenceTarget()
    mothers = (ClassSerializationEvent, PersonPreferenceEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationEvent",
        "event": "person preference serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference serialization event",
        "classDescription": "class contained all basic information/functinality of a person preference serialization event"
    }
