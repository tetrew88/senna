"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedLogFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedLogFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedLogFileState
    target = EncryptedLogFileTarget()
    mothers = (FailedChangeEncryptedFileState, FailedChangeLogFileState, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "encryptedLogFileStateError",
        "event": "failed change encrypted log file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted log file state error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted log file state error"
    }
