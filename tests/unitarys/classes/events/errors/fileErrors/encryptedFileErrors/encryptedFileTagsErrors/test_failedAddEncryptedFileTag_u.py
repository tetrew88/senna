"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedAddEncryptedFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddEncryptedFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddEncryptedFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddEncryptedFileTag
    target = EncryptedFileTarget()
    mothers = (FailedAddFileTag, EncryptedFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "encryptedFileTagsError",
        "event": "failed add encrypted file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add encrypted file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add encrypted file tag error"
    }
