"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedRenameLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameLogFile
    target = LogFileTarget()
    mothers = (FailedRenameFile, LogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "logFileManipulationError",
        "event": "failed rename log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename log file error",
        "classDescription": "class contained all basic information/functinality of a failed rename log file error"
    }
