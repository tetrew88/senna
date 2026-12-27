"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedAppendJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedAppendJsonFile, FailedAppendLogFile, JsonLogFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonLogFileWriteError",
        "event": "failed append json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append json log file error",
        "classDescription": "class contained all basic information/functinality of a failed append json log file error"
    }
