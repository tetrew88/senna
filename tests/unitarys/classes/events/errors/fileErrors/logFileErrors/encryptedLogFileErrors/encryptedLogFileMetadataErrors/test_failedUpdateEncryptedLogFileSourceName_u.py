"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileSourceName
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileSourceName, FailedUpdateLogFileSourceName, EncryptedLogFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "encryptedLogFileMetadataError",
        "event": "failed update encrypted log file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file source name error"
    }
