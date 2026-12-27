"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedDeleteJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedDeleteJsonFile, FailedDeleteLogFile, JsonLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonLogFileManipulationError",
        "event": "failed delete json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete json log file error",
        "classDescription": "class contained all basic information/functinality of a failed delete json log file error"
    }
