"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedLoadEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedLoadFile, EncryptedFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedFileStorageError",
        "event": "failed load encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed load encrypted file error"
    }
