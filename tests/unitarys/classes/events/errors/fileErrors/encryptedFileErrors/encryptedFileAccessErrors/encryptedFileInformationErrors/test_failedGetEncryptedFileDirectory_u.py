"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileDirectory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileDirectory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileDirectory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileDirectory
    target = EncryptedFileTarget()
    mothers = (FailedGetFileDirectory, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file directory",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file directory error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file directory error"
    }
