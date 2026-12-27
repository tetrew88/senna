"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileSize
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileSize, FailedGetLogFileSize, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file size error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file size error"
    }
