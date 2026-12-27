"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedCreateLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateLogFile
    target = LogFileTarget()
    mothers = (FailedCreateFile, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "failed create log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create log file error",
        "classDescription": "class contained all basic information/functinality of a failed create log file error"
    }
