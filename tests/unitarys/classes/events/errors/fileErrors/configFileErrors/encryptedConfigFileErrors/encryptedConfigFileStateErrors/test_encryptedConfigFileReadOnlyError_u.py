"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileReadOnlyError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileReadOnlyError, ConfigFileReadOnlyError, EncryptedConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedConfigFileStateError",
        "event": "encrypted config file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted config file read only error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file read only error"
    }
