"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedSaveBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedSaveBytesFile, FailedSaveLogFile, BytesLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "bytesLogFileStorageError",
        "event": "failed save bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed save bytes log file error"
    }
