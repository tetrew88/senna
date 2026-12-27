"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileStorageEvent
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileStorageEvent, LogFileStorageEvent, EncryptedLogFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedLogFileStorageEvent",
        "event": "encrypted log file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file storage event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file storage event"
    }
