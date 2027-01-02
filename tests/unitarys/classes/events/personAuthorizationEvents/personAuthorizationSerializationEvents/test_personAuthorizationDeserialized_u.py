"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationDeserialized
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationEvent",
        "event": "person authorization deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization deserialized event",
        "classDescription": "class contained all basic information/functinality of a person authorization deserialized event"
    }
