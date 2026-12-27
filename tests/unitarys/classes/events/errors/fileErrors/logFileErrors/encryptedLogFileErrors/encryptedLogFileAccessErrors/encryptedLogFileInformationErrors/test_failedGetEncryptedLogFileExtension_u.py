"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileExtension
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileExtension, FailedGetLogFileExtension, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file extension error"
    }
