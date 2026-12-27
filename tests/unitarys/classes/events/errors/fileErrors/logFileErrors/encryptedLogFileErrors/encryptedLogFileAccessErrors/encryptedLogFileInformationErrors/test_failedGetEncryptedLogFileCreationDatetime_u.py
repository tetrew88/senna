"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileCreationDatetime
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileCreationDatetime, FailedGetLogFileCreationDatetime, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file creation datetime error"
    }
