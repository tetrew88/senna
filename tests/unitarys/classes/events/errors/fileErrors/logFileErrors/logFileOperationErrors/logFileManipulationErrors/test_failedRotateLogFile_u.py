"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.failedRotateLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRotateLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRotateLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRotateLogFile
    target = LogFileTarget()
    mothers = (LogFileManipulationError,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "logFileManipulationError",
        "event": "failed rotate log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rotate log file error",
        "classDescription": "class contained all basic information/functinality of a failed rotate log file error"
    }
