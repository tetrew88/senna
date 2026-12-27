"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedMoveLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveLogFile
    target = LogFileTarget()
    mothers = (FailedMoveFile, LogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "logFileManipulationError",
        "event": "failed move log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move log file error",
        "classDescription": "class contained all basic information/functinality of a failed move log file error"
    }
