"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedUnregisterBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedUnregisterBytesFile, FailedUnregisterLogFile, BytesLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "bytesLogFileStorageError",
        "event": "failed unregister bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister bytes log file error"
    }
