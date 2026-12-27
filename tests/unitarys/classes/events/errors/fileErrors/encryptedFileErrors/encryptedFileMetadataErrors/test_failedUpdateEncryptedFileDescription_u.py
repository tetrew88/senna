"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileDescription
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileDescription, EncryptedFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "encryptedFileMetadataError",
        "event": "failed update encrypted file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file description error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file description error"
    }
