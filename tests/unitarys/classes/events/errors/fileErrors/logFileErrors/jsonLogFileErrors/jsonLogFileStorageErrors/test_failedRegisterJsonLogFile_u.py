"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedRegisterJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedRegisterJsonFile, FailedRegisterLogFile, JsonLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "jsonLogFileStorageError",
        "event": "failed register json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register json log file error",
        "classDescription": "class contained all basic information/functinality of a failed register json log file error"
    }
