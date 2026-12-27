"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileSerializationErrors.failedSerializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeEncryptedConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
    mothers = (FailedSerializeEncryptedFile, FailedSerializeConfigFile, EncryptedConfigFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedConfigFileSerializationError",
        "event": "failed serialize encrypted config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize encrypted config file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize encrypted config file error"
    }
