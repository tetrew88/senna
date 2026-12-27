"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStorageEvents.encryptedConfigFileSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileSaved
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileSaved, ConfigFileSaved, EncryptedConfigFileStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedConfigFileStorageEvent",
        "event": "encrypted config file saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file saved event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file saved event"
    }
