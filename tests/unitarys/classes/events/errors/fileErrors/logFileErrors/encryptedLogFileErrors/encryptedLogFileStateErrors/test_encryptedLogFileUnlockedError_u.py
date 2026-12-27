"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileUnlockedError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileUnlockedError, LogFileUnlockedError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted log file unlocked error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file unlocked error"
    }
