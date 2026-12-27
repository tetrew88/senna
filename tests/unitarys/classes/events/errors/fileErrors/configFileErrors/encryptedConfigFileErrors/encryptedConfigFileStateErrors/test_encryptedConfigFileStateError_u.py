"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileStateError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileStateError, ConfigFileStateError, EncryptedConfigFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file state error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file state error of the core"
    }
