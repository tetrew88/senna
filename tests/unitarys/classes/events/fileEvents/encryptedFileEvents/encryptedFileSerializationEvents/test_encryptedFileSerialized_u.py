"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileSerializationEvents.encryptedFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileSerialized
    target = EncryptedFileTarget()
    mothers = (FileSerialized, EncryptedFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedFileSerializationEvent",
        "event": "encrypted file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file serialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted file serialized event"
    }
