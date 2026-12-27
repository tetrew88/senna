"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedDeserializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedDeserializeEncryptedFile, FailedDeserializeConfigFile, EncryptedConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationError",
        "event": "failed deserialize encrypted config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize encrypted config file error"
    }
