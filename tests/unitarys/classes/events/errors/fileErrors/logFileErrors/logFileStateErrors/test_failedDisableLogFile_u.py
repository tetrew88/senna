"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedDisableLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableLogFile
    target = LogFileTarget()
    mothers = (FailedDisableFile, LogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "logFileStateError",
        "event": "failed disable log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable log file error",
        "classDescription": "class contained all basic information/functinality of a failed disable log file error"
    }
