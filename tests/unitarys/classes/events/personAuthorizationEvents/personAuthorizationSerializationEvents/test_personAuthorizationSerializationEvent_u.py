"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationSerializationEvent
    target = PersonAuthorizationTarget()
    mothers = (ClassSerializationEvent, PersonAuthorizationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationEvent",
        "event": "person authorization serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization serialization event",
        "classDescription": "class contained all basic information/functinality of a person authorization serialization event"
    }
