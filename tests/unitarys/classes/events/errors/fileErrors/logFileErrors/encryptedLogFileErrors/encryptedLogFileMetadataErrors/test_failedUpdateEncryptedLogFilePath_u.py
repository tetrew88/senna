"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFilePath
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFilePath, FailedUpdateLogFilePath, EncryptedLogFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "encryptedLogFileMetadataError",
        "event": "failed update encrypted log file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file path error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file path error"
    }
