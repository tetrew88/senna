"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedResetBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetBytesLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetBytesLogFileTimeToLive
    target = BytesLogFileTarget()
    mothers = (FailedResetBytesFileTimeToLive, FailedResetLogFileTimeToLive, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed reset bytes log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset bytes log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset bytes log file time to live error"
    }
