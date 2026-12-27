"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedInitializeJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedInitializeJsonFile, FailedInitializeLogFile, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed initialize json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize json log file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize json log file error"
    }
