"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedAnalyzeEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeEncryptedFile
    target = EncryptedFileTarget()
    mothers = (EncryptedFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "encryptedFileInformationError",
        "event": "failed analyze encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze encrypted file error"
    }
