"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedAddEncryptedLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddEncryptedLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddEncryptedLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddEncryptedLogFileTag
    target = EncryptedLogFileTarget()
    mothers = (FailedAddEncryptedFileTag, FailedAddLogFileTag, EncryptedLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "encryptedLogFileTagsError",
        "event": "failed add encrypted log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add encrypted log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add encrypted log file tag error"
    }
