"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedCloneEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedCloneFile, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed clone encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed clone encrypted file error"
    }
