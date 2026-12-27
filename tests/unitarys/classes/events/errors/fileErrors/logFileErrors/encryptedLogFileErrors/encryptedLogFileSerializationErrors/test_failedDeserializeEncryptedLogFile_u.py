"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedDeserializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedDeserializeEncryptedFile, FailedDeserializeLogFile, EncryptedLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationError",
        "event": "failed deserialize encrypted log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize encrypted log file error"
    }
