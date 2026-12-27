"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileTimeToLive
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileTimeToLive, FailedUpdateLogFileTimeToLive, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "failed update bytes log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file time to live error"
    }
