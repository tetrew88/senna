"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedReadEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedReadFile, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedFileAccessError",
        "event": "failed read encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed read encrypted file error"
    }
