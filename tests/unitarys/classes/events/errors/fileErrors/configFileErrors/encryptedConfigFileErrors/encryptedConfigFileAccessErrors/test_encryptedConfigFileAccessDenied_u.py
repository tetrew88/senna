"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAccessDenied
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAccessDenied, ConfigFileAccessDenied, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedConfigFileAccessError",
        "event": "encrypted config file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of encrypted config file access denied error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file access denied error"
    }
