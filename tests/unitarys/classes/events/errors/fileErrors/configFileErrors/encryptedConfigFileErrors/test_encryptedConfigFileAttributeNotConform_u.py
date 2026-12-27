"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileAttributeNotConform
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileAttributeNotConform, ConfigFileAttributeNotConform, EncryptedConfigFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "encryptedConfigFileError",
        "event": "encrypted config file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of encrypted config file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted config file attribute not conform error"
    }
