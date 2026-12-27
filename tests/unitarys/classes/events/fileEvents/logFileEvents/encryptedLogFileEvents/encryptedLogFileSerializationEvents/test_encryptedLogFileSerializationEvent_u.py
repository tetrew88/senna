"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileSerializationEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileSerializationEvent, LogFileSerializationEvent, EncryptedLogFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationEvent",
        "event": "encrypted log file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file serialization event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file serialization event"
    }
