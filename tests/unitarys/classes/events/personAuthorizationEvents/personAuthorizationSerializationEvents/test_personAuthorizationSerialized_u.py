"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationSerializationEvents.personAuthorizationSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationSerialized
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "personAuthorizationSerializationEvent",
        "event": "person authorization serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization serialized event",
        "classDescription": "class contained all basic information/functinality of a person authorization serialized event"
    }
