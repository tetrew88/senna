"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedRemoveEncryptedFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveEncryptedFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveEncryptedFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveEncryptedFileTag
    target = EncryptedFileTarget()
    mothers = (FailedRemoveFileTag, EncryptedFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "encryptedFileTagsError",
        "event": "failed remove encrypted file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove encrypted file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove encrypted file tag error"
    }
