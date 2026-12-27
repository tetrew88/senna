"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileLockedError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileLockedError, LogFileLockedError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of encrypted log file locked error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file locked error"
    }
