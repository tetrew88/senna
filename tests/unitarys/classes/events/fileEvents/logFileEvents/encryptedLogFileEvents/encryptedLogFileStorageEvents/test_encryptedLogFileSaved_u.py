"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileSaved
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileSaved, LogFileSaved, EncryptedLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedLogFileStorageEvent",
        "event": "encrypted log file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file saved event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file saved event"
    }
