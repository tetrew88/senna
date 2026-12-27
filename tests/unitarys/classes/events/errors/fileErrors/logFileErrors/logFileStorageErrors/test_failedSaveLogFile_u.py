"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedSaveLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveLogFile
    target = LogFileTarget()
    mothers = (FailedSaveFile, LogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "logFileStorageError",
        "event": "failed save log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save log file error",
        "classDescription": "class contained all basic information/functinality of a failed save log file error"
    }
