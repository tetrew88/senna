"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonLogFileTimeToLive
    target = JsonLogFileTarget()
    mothers = (FailedUpdateJsonFileTimeToLive, FailedUpdateLogFileTimeToLive, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed update json log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update json log file time to live error"
    }
