"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFilePriorityError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFilePriorityError, ConfigFilePriorityError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted config file priority error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file priority error"
    }
