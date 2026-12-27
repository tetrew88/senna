"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.encryptedConfigFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileWriteError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileWriteError, ConfigFileWriteError, EncryptedConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileWriteError",
        "event": "encrypted config file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file write error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file write error of the core"
    }
