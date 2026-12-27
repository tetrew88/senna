"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileUnlockedError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileUnlockedError, ConfigFileUnlockedError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted config file unlocked error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file unlocked error"
    }
