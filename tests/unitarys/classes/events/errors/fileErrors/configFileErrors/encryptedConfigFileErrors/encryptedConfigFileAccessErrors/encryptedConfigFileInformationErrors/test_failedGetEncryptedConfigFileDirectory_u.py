"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileDirectory
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileDirectory, FailedGetConfigFileDirectory, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file directory error"
    }
