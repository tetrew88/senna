"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedGetEncryptedLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedLogFileModificationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedLogFileModificationDatetime
    target = EncryptedLogFileTarget()
    mothers = (FailedGetEncryptedFileModificationDatetime, FailedGetLogFileModificationDatetime, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed get encrypted log file modification datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted log file modification datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted log file modification datetime error"
    }
