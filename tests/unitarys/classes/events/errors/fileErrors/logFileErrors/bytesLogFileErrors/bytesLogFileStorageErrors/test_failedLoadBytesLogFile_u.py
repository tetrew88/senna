"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedLoadBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedLoadBytesFile, FailedLoadLogFile, BytesLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "bytesLogFileStorageError",
        "event": "failed load bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed load bytes log file error"
    }
