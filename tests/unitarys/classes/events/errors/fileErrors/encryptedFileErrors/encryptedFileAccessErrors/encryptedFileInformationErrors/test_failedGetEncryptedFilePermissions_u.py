"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedGetEncryptedFilePermissions import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetEncryptedFilePermissions_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetEncryptedFilePermissions

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetEncryptedFilePermissions
    target = EncryptedFileTarget()
    mothers = (FailedGetFilePermissions, EncryptedFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedFileInformationError",
        "event": "failed get encrypted file permissions",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get encrypted file permissions error",
        "classDescription": "class contained all basic information/functinality of a failed get encrypted file permissions error"
    }
