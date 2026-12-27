"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAccessError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAccessError, ConfigFileAccessError, EncryptedConfigFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedConfigFileAccessError",
        "event": "encrypted config file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted config file access error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file access error of the core"
    }
