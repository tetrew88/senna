"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeySerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeySerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeySerializationEvent
    target = SecretKeyTarget()
    mothers = (ClassSerializationEvent, SecretKeyEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationEvent",
        "event": "secret key serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key serialization event",
        "classDescription": "class contained all basic information/functinality of a secret key serialization event"
    }
