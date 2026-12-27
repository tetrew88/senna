"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileLockedError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileLockedError, ConfigFileLockedError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of encrypted config file locked error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file locked error"
    }
