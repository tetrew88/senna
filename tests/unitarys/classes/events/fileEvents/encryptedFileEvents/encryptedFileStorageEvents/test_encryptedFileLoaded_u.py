"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileLoaded
    target = EncryptedFileTarget()
    mothers = (FileLoaded, EncryptedFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedFileStorageEvent",
        "event": "encrypted file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file loaded event",
        "classDescription": "class contained all basic information/functinality of an encrypted file loaded event"
    }
