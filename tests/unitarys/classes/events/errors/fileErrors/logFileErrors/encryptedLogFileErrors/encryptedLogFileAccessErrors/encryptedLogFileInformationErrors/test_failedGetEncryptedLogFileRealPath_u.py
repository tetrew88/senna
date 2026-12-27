"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileRealPath
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileRealPath, FailedGetLogFileRealPath, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file real path error"
    }
