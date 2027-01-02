"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPreferenceSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPreferenceSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPreferenceSerialized
    target = PersonPreferenceTarget()
    mothers = (PersonPreferenceSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personPreferenceSerializationEvent",
        "event": "person preference serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person preference serialized event",
        "classDescription": "class contained all basic information/functinality of a person preference serialized event"
    }
