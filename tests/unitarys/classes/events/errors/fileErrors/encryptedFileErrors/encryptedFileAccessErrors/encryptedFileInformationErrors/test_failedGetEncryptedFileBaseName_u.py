"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileBaseName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileBaseName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileBaseName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileBaseName
    target = EncryptedFileTarget()
    mothers = (FailedGetFileBaseName, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file base name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file base name error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file base name error"
    }
