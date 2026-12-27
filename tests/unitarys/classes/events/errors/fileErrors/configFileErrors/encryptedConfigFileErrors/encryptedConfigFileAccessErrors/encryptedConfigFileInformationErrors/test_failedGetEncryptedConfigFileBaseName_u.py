"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileBaseName
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileBaseName, FailedGetConfigFileBaseName, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file base name error"
    }
