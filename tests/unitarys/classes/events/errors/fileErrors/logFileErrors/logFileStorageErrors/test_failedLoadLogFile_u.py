"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedLoadLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadLogFile
    target = LogFileTarget()
    mothers = (FailedLoadFile, LogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "logFileStorageError",
        "event": "failed load log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load log file error",
        "classDescription": "class contained all basic information/functinality of a failed load log file error"
    }
