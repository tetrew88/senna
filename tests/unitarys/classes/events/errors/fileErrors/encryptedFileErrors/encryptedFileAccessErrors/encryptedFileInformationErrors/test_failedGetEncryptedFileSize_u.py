"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileSize import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileSize_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileSize

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileSize
    target = EncryptedFileTarget()
    mothers = (FailedGetFileSize, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file size",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file size error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file size error"
    }
