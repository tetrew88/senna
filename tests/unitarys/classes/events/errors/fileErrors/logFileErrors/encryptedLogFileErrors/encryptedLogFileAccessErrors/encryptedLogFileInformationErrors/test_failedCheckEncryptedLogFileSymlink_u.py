"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileSymlink
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileSymlink, FailedCheckLogFileSymlink, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file symlink error"
    }
