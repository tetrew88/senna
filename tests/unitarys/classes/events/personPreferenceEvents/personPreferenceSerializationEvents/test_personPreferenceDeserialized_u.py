"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceDeserialized
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationEvent",
        "event": "person preference deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference deserialized event",
        "classDescription": "class contained all basic information/functinality of a person preference deserialized event"
    }
