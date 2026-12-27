"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileDescription
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileDescription, FailedUpdateLogFileDescription, EncryptedLogFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "encryptedLogFileMetadataError",
        "event": "failed update encrypted log file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file description error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file description error"
    }
