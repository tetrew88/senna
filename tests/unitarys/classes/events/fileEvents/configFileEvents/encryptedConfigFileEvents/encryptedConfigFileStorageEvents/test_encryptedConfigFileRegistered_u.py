"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileRegistered
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileRegistered, ConfigFileRegistered, EncryptedConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedConfigFileStorageEvent",
        "event": "encrypted config file registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file registered event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file registered event"
    }
