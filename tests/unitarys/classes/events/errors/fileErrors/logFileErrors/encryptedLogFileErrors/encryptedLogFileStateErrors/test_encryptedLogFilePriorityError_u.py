"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFilePriorityError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFilePriorityError, LogFilePriorityError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted log file priority error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file priority error"
    }
