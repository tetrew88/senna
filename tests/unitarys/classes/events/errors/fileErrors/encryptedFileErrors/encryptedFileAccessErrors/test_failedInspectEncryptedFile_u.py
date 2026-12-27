"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedInspectEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedInspectFile, EncryptedFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedFileAccessError",
        "event": "failed inspect encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect encrypted file error"
    }
