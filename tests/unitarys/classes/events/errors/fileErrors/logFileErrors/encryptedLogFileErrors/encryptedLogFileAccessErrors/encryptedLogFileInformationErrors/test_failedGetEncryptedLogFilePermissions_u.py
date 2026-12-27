"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFilePermissions
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFilePermissions, FailedGetLogFilePermissions, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file permissions error"
    }
