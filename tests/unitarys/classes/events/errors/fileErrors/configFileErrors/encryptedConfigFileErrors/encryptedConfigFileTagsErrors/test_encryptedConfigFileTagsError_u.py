"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.encryptedConfigFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileTagsError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileTagsError, ConfigFileTagsError, EncryptedConfigFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedConfigFileTagsError",
        "event": "encrypted config file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file tags error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file tags error of the core"
    }
