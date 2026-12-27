"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.encryptedConfigFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileInformationError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileInformationError, ConfigFileInformationError, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "encrypted config file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file information error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file information error"
    }
