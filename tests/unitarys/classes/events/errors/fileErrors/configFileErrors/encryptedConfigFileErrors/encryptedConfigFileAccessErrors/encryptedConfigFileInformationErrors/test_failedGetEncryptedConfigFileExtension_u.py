"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileExtension
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetEncryptedFileExtension, FailedGetConfigFileExtension, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file extension error"
    }
