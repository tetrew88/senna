"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFilePath
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFilePath, FailedGetLogFilePath, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file path error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file path error"
    }
