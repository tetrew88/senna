"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedUpdateEncryptedLogFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileTags
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileTags, FailedUpdateLogFileTags, EncryptedLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "encryptedLogFileTagsError",
        "event": "failed update encrypted log file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file tags error"
    }
