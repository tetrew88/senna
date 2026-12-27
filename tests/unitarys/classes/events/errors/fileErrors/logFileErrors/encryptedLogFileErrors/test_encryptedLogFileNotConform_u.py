"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileNotConform
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileNotConform, LogFileNotConform, EncryptedLogFileError)
    defaultValues = {
        "eventType": "encryptedLogFileError",
        "event": "encrypted log file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of encrypted log file not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file not conform error"
    }
