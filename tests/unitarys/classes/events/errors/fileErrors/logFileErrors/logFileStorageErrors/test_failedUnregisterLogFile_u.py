"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedUnregisterLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterLogFile
    target = LogFileTarget()
    mothers = (FailedUnregisterFile, LogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "logFileStorageError",
        "event": "failed unregister log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister log file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister log file error"
    }
