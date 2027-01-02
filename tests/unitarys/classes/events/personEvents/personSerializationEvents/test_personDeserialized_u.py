"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonDeserialized
    target = PersonTarget()
    mothers = (PersonSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationEvent",
        "event": "person deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person deserialized event",
        "classDescription": "class contained all basic information/functinality of a person deserialized event"
    }
