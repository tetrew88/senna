"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileSerializationEvents.encryptedLogFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileSerialized
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileSerialized, LogFileSerialized, EncryptedLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationEvent",
        "event": "encrypted log file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file serialized event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file serialized event"
    }
