"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileStateError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileStateError, LogFileStateError, EncryptedLogFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted log file state error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file state error of the core"
    }
