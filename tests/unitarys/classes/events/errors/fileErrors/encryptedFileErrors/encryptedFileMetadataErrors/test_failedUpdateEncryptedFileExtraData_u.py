"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileExtraData
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileExtraData, EncryptedFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "encryptedFileMetadataError",
        "event": "failed update encrypted file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file extra data error"
    }
