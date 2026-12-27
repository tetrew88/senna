"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileName
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileName, FailedGetConfigFileName, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file name error"
    }
