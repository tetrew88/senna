"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileStorageEvent
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileStorageEvent, ConfigFileStorageEvent, EncryptedConfigFileEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedConfigFileStorageEvent",
        "event": "encrypted config file storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file storage event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file storage event"
    }
