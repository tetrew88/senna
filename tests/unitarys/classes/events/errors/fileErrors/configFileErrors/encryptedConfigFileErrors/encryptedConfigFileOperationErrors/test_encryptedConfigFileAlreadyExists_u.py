"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAlreadyExists
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAlreadyExists, ConfigFileAlreadyExists, EncryptedConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedConfigFileOperationError",
        "event": "encrypted config file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted config file already exists error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file already exists error"
    }
