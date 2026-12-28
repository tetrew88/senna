"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileSerialized
    target = SecretKeyFileTarget()
    mothers = (FileSerialized, SecretKeyFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationEvent",
        "event": "secret key file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file serialized event",
        "classDescription": "class contained all basic information/functinality of a secret key file serialized event"
    }
