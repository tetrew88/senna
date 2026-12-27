"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.encryptedLogFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileSerializationError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileSerializationError, LogFileSerializationError, EncryptedLogFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "encryptedLogFileSerializationError",
        "event": "encrypted log file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file serialization error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file serialization error of the core"
    }
