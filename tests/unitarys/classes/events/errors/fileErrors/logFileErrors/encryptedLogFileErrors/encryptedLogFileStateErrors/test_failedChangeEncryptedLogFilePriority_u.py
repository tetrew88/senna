"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedChangeEncryptedLogFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeEncryptedLogFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeEncryptedLogFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeEncryptedLogFilePriority
    target = EncryptedLogFileTarget()
    mothers = (FailedChangeEncryptedFilePriority, FailedChangeLogFilePriority, EncryptedLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "encryptedLogFileStateError",
        "event": "failed change encrypted log file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change encrypted log file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change encrypted log file priority error"
    }
