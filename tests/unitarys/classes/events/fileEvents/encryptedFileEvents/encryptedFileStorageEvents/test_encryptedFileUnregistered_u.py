"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileUnregistered
    target = EncryptedFileTarget()
    mothers = (FileUnregistered, EncryptedFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedFileStorageEvent",
        "event": "encrypted file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file unregistered event",
        "classDescription": "class contained all basic information/functinality of an encrypted file unregistered event"
    }
