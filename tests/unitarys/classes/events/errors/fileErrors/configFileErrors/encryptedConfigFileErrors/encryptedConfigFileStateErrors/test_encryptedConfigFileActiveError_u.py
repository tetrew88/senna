"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileActiveError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileActiveError, ConfigFileActiveError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted config file active error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file active error"
    }
