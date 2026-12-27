"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileDeserialized
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileDeserialized, LogFileDeserialized, EncryptedLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationEvent",
        "event": "encrypted log file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file deserialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file deserialized event"
    }
