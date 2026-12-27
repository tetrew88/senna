"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileIdentity
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileIdentity, EncryptedFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "encryptedFileMetadataError",
        "event": "failed update encrypted file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file identity error"
    }
