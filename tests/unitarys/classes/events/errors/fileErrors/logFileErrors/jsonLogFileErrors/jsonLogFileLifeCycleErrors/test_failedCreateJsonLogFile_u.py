"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCreateJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedCreateJsonFile, FailedCreateLogFile, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed create json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create json log file error",
        "classDescription": "class contained all basic information/functinality of a failed create json log file error"
    }
