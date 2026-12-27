"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedCreateEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedCreateFile, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed create encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed create encrypted file error"
    }
