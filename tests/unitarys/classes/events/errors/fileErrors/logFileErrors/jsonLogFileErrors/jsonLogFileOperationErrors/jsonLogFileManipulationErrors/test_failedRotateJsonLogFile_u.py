"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.failedRotateJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRotateJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRotateJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRotateJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedRotateLogFile, JsonLogFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "jsonLogFileManipulationError",
        "event": "failed rotate json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rotate json log file error",
        "classDescription": "class contained all basic information/functinality of a failed rotate json log file error"
    }
