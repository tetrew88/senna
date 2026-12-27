"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedSaveJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedSaveJsonFile, FailedSaveLogFile, JsonLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "jsonLogFileStorageError",
        "event": "failed save json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save json log file error",
        "classDescription": "class contained all basic information/functinality of a failed save json log file error"
    }
