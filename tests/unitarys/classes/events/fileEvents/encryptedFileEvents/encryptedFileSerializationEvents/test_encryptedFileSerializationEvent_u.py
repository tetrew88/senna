"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileSerializationEvent
    target = EncryptedFileTarget()
    mothers = (FileSerializationEvent, EncryptedFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationEvent",
        "event": "encrypted file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file serialization event",
        "classDescription": "class contained all basic information/functinality of an encrypted file serialization event"
    }
