"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedCopyLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyLogFile
    target = LogFileTarget()
    mothers = (FailedCopyFile, LogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "logFileManipulationError",
        "event": "failed copy log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy log file error",
        "classDescription": "class contained all basic information/functinality of a failed copy log file error"
    }
