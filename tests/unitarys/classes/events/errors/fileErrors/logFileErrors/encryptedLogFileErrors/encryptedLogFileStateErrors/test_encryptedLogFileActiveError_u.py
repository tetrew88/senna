"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileActiveError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileActiveError, LogFileActiveError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted log file active error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file active error"
    }
