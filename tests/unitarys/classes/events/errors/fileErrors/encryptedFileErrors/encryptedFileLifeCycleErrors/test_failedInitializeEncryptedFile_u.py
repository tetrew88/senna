"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedInitializeEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedInitializeFile, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed initialize encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize encrypted file error"
    }
