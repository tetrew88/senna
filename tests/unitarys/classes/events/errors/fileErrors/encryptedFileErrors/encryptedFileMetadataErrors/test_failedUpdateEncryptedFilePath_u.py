"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFilePath
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFilePath, EncryptedFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "encryptedFileMetadataError",
        "event": "failed update encrypted file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file path error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file path error"
    }
