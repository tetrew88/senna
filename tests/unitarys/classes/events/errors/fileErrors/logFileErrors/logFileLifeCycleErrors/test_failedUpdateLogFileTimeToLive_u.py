"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateLogFileTimeToLive
    target = LogFileTarget()
    mothers = (FailedUpdateFileTimeToLive, LogFileLifeCycleError)
    defaultValues = {
        "eventType": "logFileLifeCycleError",
        "event": "failed update log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update log file time to live error"
    }
