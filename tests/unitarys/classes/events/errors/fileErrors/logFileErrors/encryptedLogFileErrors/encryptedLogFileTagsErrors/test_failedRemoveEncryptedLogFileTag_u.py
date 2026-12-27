"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedRemoveEncryptedLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveEncryptedLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveEncryptedLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveEncryptedLogFileTag
    target = EncryptedLogFileTarget()
    mothers = (FailedRemoveEncryptedFileTag, FailedRemoveLogFileTag, EncryptedLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "encryptedLogFileTagsError",
        "event": "failed remove encrypted log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove encrypted log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove encrypted log file tag error"
    }
