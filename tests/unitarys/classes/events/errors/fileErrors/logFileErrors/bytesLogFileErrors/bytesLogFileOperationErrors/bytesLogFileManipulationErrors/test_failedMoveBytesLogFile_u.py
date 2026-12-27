"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.failedMoveBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedMoveBytesFile, FailedMoveLogFile, BytesLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesLogFileManipulationError",
        "event": "failed move bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed move bytes log file error"
    }
