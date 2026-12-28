"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeyDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyDeserialized
    target = SecretKeyTarget()
    mothers = (SecretKeySerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationEvent",
        "event": "secret key deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key deserialized event",
        "classDescription": "class contained all basic information/functinality of a secret key deserialized event"
    }
