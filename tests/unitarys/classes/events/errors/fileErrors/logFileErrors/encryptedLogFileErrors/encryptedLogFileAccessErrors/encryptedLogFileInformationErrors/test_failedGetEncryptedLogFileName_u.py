"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileName
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileName, FailedGetLogFileName, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file name error"
    }
