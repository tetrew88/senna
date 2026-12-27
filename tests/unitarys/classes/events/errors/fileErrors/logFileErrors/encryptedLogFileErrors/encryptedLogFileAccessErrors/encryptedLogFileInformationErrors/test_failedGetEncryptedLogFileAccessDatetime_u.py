"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileAccessDatetime
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileAccessDatetime, FailedGetLogFileAccessDatetime, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file access datetime error"
    }
