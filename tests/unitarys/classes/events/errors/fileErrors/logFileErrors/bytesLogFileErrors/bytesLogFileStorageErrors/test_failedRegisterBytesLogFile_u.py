"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.failedRegisterBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedRegisterBytesFile, FailedRegisterLogFile, BytesLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "bytesLogFileStorageError",
        "event": "failed register bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed register bytes log file error"
    }
