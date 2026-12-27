"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileReadOnlyError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileReadOnlyError, LogFileReadOnlyError, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "encryptedLogFileStateError",
        "event": "encrypted log file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of encrypted log file read only error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file read only error"
    }
