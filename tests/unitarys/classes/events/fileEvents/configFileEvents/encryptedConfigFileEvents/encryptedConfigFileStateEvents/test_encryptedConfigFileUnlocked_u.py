"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.encryptedConfigFileEvents.encryptedConfigFileStateEvents.encryptedConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileUnlocked
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileUnlocked, ConfigFileUnlocked, EncryptedConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateEvent",
        "event": "encrypted config file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file unlocked event",
        "classDescription": "class contained all basic information/functinality of an encrypted config file unlocked event"
    }
