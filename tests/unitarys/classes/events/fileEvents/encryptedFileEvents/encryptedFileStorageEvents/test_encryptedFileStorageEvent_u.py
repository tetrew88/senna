"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileStorageEvent
    target = EncryptedFileTarget()
    mothers = (FileStorageEvent, EncryptedFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedFileStorageEvent",
        "event": "encrypted file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file storage event",
        "classDescription": "class contained all basic information/functinality of an encrypted file storage event"
    }
