"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileCreationDatetime
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileCreationDatetime, FailedGetConfigFileCreationDatetime, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file creation datetime error"
    }
