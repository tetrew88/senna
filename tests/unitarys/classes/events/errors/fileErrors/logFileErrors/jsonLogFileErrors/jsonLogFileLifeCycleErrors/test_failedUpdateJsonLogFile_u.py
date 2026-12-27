"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFile, FailedUpdateLogFile, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed update json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file error"
    }
