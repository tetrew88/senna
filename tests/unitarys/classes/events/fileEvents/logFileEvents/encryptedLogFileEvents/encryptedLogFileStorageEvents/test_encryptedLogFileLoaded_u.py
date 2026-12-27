"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileLoaded
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileLoaded, LogFileLoaded, EncryptedLogFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedLogFileStorageEvent",
        "event": "encrypted log file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file loaded event",
        "classDescription": "class contained all basic information/functinality of an encrypted log file loaded event"
    }
