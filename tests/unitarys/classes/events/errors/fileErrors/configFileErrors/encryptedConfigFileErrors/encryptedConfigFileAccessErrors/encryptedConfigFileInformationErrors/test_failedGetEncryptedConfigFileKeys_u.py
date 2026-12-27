"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedGetEncryptedConfigFileKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedConfigFileKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedConfigFileKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedConfigFileKeys
    target = EncryptedConfigFileTarget()
    mothers = (FailedGetConfigFileKeys, EncryptedConfigFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedConfigFileInformationError",
        "event": "failed get encrypted config file keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted config file keys error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted config file keys error"
    }
