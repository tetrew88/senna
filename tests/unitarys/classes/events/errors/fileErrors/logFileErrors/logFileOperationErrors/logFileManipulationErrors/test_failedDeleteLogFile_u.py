"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedDeleteLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteLogFile
    target = LogFileTarget()
    mothers = (FailedDeleteFile, LogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "logFileManipulationError",
        "event": "failed delete log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete log file error",
        "classDescription": "class contained all basic information/functinality of a failed delete log file error"
    }
