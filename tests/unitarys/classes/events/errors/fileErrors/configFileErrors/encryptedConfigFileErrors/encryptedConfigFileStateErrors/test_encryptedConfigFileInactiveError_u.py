"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileInactiveError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileInactiveError, ConfigFileInactiveError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted config file inactive error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file inactive error"
    }
