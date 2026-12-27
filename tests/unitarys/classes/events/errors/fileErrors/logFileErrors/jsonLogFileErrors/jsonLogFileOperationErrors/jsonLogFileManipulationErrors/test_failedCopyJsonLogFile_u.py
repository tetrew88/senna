"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedCopyJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedCopyJsonFile, FailedCopyLogFile, JsonLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonLogFileManipulationError",
        "event": "failed copy json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy json log file error",
        "classDescription": "class contained all basic information/functinality of a failed copy json log file error"
    }
