"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileUnregistered
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileUnregistered, LogFileUnregistered, EncryptedLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedLogFileStorageEvent",
        "event": "encrypted log file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file unregistered event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file unregistered event"
    }
