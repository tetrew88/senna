"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedCloneJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedCloneJsonFile, FailedCloneLogFile, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed clone json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone json log file error",
        "classDescription": "class contained all basic information/functinality of a failed clone json log file error"
    }
