"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileNotFound
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileNotFound, ConfigFileNotFound, EncryptedConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileOperationError",
        "event": "encrypted config file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of encrypted config file not found error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file not found error"
    }
