"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.invalidEncryptedConfigFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedConfigFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedConfigFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedConfigFileData
    target = EncryptedConfigFileTarget()
    mothers = (InvalidEncryptedFileData, InvalidConfigFileData, EncryptedConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedConfigFileWriteError",
        "event": "invalid encrypted config file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted config file data error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted config file data error"
    }
