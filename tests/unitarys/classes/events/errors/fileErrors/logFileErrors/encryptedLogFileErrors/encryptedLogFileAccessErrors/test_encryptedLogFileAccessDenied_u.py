"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAccessDenied
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAccessDenied, LogFileAccessDenied, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedLogFileAccessError",
        "event": "encrypted log file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of encrypted log file access denied error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file access denied error"
    }
