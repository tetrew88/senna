"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileAccessDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileAccessDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileAccessDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileAccessDatetime
    target = EncryptedFileTarget()
    mothers = (FailedGetFileAccessDatetime, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file access datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file access datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file access datetime error"
    }
