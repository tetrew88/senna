"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFile, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed update encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file error"
    }
