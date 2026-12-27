"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedResetBytesFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetBytesFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetBytesFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetBytesFileTimeToLive
    target = BytesFileTarget()
    mothers = (FailedResetFileTimeToLive, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed reset bytes file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset bytes file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset bytes file time to live error"
    }
