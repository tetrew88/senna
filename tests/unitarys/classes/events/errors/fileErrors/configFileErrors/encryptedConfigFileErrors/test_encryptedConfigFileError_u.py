"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedConfigFileEvent, EncryptedFileError, ConfigFileError)
    defaultValues = {
        "eventType": "encryptedConfigFileError",
        "event": "encrypted config file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted config file error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file error of the core"
    }
