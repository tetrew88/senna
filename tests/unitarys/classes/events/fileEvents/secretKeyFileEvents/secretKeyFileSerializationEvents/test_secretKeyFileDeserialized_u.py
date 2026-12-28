"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileDeserialized
    target = SecretKeyFileTarget()
    mothers = (FileDeserialized, SecretKeyFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationEvent",
        "event": "secret key file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file deserialized event",
        "classDescription": "class contained all basic information/functinality of a secret key file deserialized event"
    }
