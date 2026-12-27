"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileIdentity
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileIdentity, FailedUpdateLogFileIdentity, EncryptedLogFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "encryptedLogFileMetadataError",
        "event": "failed update encrypted log file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file identity error"
    }
