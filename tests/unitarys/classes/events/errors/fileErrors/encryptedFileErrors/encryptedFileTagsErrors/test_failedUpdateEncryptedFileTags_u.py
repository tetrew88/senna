"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedUpdateEncryptedFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileTags
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileTags, EncryptedFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "encryptedFileTagsError",
        "event": "failed update encrypted file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file tags error"
    }
