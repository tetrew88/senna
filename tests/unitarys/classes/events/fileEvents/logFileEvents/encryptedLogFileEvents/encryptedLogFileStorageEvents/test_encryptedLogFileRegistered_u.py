"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileRegistered
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileRegistered, LogFileRegistered, EncryptedLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedLogFileStorageEvent",
        "event": "encrypted log file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file registered event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file registered event"
    }
