"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileBaseName
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileBaseName, FailedGetLogFileBaseName, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file base name error"
    }
