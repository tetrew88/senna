"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileManipulationErrors.encryptedLogFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileManipulationError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileManipulationError, LogFileManipulationError, EncryptedLogFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "encryptedLogFileManipulationError",
        "event": "encrypted log file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file manipulation error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file manipulation error of the core"
    }
