"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRenameJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedRenameJsonFile, FailedRenameLogFile, JsonLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonLogFileManipulationError",
        "event": "failed rename json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename json log file error",
        "classDescription": "class contained all basic information/functinality of a failed rename json log file error"
    }
