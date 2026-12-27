"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileExtraData
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileExtraData, FailedUpdateLogFileExtraData, EncryptedLogFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "encryptedLogFileMetadataError",
        "event": "failed update encrypted log file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file extra data error"
    }
