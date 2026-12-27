"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileRealPath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileRealPath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileRealPath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileRealPath
    target = EncryptedFileTarget()
    mothers = (FailedGetFileRealPath, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file real path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file real path error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file real path error"
    }
