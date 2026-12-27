"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFilePath
    target = EncryptedFileTarget()
    mothers = (FailedGetFilePath, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file path error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file path error"
    }
