"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileFormat
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileFormat, FailedGetConfigFileFormat, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file format",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file format error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file format error"
    }
