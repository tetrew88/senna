"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileSourceName
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileSourceName, EncryptedFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "encryptedFileMetadataError",
        "event": "failed update encrypted file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file source name error"
    }
