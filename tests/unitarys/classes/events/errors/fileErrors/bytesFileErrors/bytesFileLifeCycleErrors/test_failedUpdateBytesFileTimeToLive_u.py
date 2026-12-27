"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedUpdateBytesFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileTimeToLive
    target = BytesFileTarget()
    mothers = (FailedUpdateFileTimeToLive, BytesFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesFileLifeCycleError",
        "event": "failed update bytes file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file time to live error"
    }
