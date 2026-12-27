"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileExpiredError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileExpiredError, LogFileExpiredError, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "encrypted log file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of encrypted log file expired error",
        "classDescription": "class contained all basic information/functinality of an encrypted log file expired error"
    }
