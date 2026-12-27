"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileUnregistered
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileUnregistered, ConfigFileUnregistered, EncryptedConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedConfigFileStorageEvent",
        "event": "encrypted config file unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file unregistered event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file unregistered event"
    }
