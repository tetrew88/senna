"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFilePermissions
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFilePermissions, FailedGetConfigFilePermissions, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file permissions error"
    }
