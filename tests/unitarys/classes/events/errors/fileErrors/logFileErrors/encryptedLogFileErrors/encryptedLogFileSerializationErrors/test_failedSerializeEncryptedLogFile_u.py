"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedSerializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedSerializeEncryptedFile, FailedSerializeLogFile, EncryptedLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationError",
        "event": "failed serialize encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize encrypted log file error"
    }
