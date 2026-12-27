"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileLifeCycleError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileLifeCycleError, LogFileLifeCycleError, EncryptedLogFileError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "encrypted log file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file life cycle error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file life cycle error of the core"
    }
