"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeySerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeySerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeySerialized
    target = SecretKeyTarget()
    mothers = (SecretKeySerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationEvent",
        "event": "secret key serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key serialized event",
        "classDescription": "class contained all basic information/functinality of a secret key serialized event"
    }
