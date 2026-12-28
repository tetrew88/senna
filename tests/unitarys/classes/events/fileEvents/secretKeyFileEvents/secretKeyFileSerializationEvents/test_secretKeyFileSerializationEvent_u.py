"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileSerializationEvent
    target = SecretKeyFileTarget()
    mothers = (FileSerializationEvent, SecretKeyFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationEvent",
        "event": "secret key file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file serialization event",
        "classDescription": "class contained all basic information/functinality of a secret key file serialization event"
    }
