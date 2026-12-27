"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileOperationError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileOperationError, ConfigFileOperationError, EncryptedConfigFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileOperationError",
        "event": "encrypted config file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file operation error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file operation error of the core"
    }
