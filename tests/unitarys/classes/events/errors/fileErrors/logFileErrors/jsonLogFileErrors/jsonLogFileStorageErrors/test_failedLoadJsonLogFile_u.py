"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedLoadJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedLoadJsonFile, FailedLoadLogFile, JsonLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "jsonLogFileStorageError",
        "event": "failed load json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load json log file error",
        "classDescription": "class contained all basic information/functinality of a failed load json log file error"
    }
