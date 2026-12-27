"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.failedRegisterLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterLogFile
    target = LogFileTarget()
    mothers = (FailedRegisterFile, LogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "logFileStorageError",
        "event": "failed register log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register log file error",
        "classDescription": "class contained all basic information/functinality of a failed register log file error"
    }
