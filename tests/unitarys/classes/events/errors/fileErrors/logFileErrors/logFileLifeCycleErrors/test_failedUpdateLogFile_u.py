"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFile
    target = LogFileTarget()
    mothers = (FailedUpdateFile, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "failed update log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file error",
        "classDescription": "class contained all basic information/functinality of a failed update log file error"
    }
