"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileDeserialized
    target = EncryptedFileTarget()
    mothers = (FileDeserialized, EncryptedFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationEvent",
        "event": "encrypted file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file deserialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted file deserialized event"
    }
