"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileCreationDatetime import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileCreationDatetime_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileCreationDatetime

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileCreationDatetime
    target = EncryptedFileTarget()
    mothers = (FailedGetFileCreationDatetime, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file creation datetime",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file creation datetime error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file creation datetime error"
    }
