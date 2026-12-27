"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.encryptedConfigFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedConfigFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedConfigFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedConfigFileSerializationError
    target = EncryptedConfigFileTarget()
    mothers = (EncryptedFileSerializationError, ConfigFileSerializationError, EncryptedConfigFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationError",
        "event": "encrypted config file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted config file serialization error",
        "classDescription": "class contained all basic information/functinality of all encrypted config file serialization error of the core"
    }
