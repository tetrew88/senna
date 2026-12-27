"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileSize
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileSize, FailedGetConfigFileSize, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file size error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file size error"
    }
