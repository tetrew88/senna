"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileFormat import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileFormat_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileFormat

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileFormat
    target = EncryptedFileTarget()
    mothers = (EncryptedFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file format",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file format error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file format error"
    }
