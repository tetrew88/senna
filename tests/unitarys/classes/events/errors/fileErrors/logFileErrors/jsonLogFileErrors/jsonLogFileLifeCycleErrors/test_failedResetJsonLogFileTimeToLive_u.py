"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedResetJsonLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetJsonLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetJsonLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetJsonLogFileTimeToLive
    target = JsonLogFileTarget()
    mothers = (FailedResetJsonFileTimeToLive, FailedResetLogFileTimeToLive, JsonLogFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonLogFileLifeCycleError",
        "event": "failed reset json log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset json log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset json log file time to live error"
    }
