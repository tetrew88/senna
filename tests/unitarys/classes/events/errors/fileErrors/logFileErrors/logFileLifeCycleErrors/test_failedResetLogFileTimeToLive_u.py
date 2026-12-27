"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedResetLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetLogFileTimeToLive
    target = LogFileTarget()
    mothers = (FailedResetFileTimeToLive, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "failed reset log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset log file time to live error"
    }
