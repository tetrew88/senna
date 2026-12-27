"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.encryptedLogFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileInformationError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileInformationError, LogFileInformationError, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "encryptedLogFileInformationError",
        "event": "encrypted log file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file information error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file information error"
    }
