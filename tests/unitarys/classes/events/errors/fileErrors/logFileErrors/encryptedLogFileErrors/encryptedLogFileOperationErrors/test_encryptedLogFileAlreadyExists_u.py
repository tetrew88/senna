"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileAlreadyExists
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileAlreadyExists, LogFileAlreadyExists, EncryptedLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedLogFileOperationError",
        "event": "encrypted log file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted log file already exists error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file already exists error"
    }
