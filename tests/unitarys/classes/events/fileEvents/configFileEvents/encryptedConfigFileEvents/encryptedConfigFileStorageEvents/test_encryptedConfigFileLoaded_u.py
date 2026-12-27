"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileLoaded
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileLoaded, ConfigFileLoaded, EncryptedConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedConfigFileStorageEvent",
        "event": "encrypted config file loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file loaded event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file loaded event"
    }
