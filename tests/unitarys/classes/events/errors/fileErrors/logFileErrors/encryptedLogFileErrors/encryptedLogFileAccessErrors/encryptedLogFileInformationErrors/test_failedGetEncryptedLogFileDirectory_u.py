"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileDirectory
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileDirectory, FailedGetLogFileDirectory, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file directory error"
    }
