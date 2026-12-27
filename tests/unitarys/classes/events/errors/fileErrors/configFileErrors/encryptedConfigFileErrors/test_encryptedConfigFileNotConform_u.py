"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileNotConform
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileNotConform, ConfigFileNotConform, EncryptedConfigFileError)
    defaultValues = {
        "eventType": "encryptedConfigFileError",
        "event": "encrypted config file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of encrypted config file not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file not conform error"
    }
