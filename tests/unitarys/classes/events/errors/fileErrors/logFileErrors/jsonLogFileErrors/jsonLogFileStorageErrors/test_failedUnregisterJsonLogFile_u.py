"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedUnregisterJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedUnregisterJsonFile, FailedUnregisterLogFile, JsonLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "jsonLogFileStorageError",
        "event": "failed unregister json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister json log file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister json log file error"
    }
