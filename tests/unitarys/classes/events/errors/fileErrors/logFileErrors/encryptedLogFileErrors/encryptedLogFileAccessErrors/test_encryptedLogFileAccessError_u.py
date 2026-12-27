"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAccessError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAccessError, LogFileAccessError, EncryptedLogFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedLogFileAccessError",
        "event": "encrypted log file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted log file access error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file access error of the core"
    }
