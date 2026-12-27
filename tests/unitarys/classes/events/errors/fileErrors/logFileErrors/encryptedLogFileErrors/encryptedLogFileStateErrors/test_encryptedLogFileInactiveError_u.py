"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileInactiveError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileInactiveError, LogFileInactiveError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted log file inactive error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file inactive error"
    }
