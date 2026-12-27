"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileAccessDatetime
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileAccessDatetime, FailedGetConfigFileAccessDatetime, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file access datetime error"
    }
