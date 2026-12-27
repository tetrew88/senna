"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileRealPath
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileRealPath, FailedGetConfigFileRealPath, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file real path error"
    }
