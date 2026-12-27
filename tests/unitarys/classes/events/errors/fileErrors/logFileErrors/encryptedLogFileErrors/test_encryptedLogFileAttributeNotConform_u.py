"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAttributeNotConform
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAttributeNotConform, LogFileAttributeNotConform, EncryptedLogFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "encryptedLogFileError",
        "event": "encrypted log file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of encrypted log file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file attribute not conform error"
    }
