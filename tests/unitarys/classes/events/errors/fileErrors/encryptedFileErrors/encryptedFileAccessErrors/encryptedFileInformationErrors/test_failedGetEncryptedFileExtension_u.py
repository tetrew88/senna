"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFileExtension import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFileExtension_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFileExtension

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFileExtension
    target = EncryptedFileTarget()
    mothers = (FailedGetFileExtension, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file extension",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file extension error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file extension error"
    }
