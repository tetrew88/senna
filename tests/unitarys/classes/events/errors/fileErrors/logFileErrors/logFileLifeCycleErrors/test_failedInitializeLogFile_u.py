"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedInitializeLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeLogFile
    target = LogFileTarget()
    mothers = (FailedInitializeFile, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "failed initialize log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize log file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize log file error"
    }
