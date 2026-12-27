"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.encryptedLogFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileTagsError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileTagsError, LogFileTagsError, EncryptedLogFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "encryptedLogFileTagsError",
        "event": "encrypted log file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file tags error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file tags error of the core"
    }
