"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonSerialized
    target = PersonTarget()
    mothers = (PersonSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personSerializationEvent",
        "event": "person serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person serialized event",
        "classDescription": "class contained all basic information/functinality of a person serialized event"
    }
