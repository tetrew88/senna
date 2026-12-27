"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileSaved
    target = EncryptedFileTarget()
    mothers = (FileSaved, EncryptedFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedFileStorageEvent",
        "event": "encrypted file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file saved event",
        "classDescription": "class contained all basic information/functinality of an encrypted file saved event"
    }
