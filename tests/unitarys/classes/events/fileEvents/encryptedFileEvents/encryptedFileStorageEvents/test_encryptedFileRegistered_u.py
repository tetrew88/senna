"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileStorageEvents.encryptedFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileRegistered
    target = EncryptedFileTarget()
    mothers = (FileRegistered, EncryptedFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedFileStorageEvent",
        "event": "encrypted file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file registered event",
        "classDescription": "class contained all basic information/functinality of an encrypted file registered event"
    }
