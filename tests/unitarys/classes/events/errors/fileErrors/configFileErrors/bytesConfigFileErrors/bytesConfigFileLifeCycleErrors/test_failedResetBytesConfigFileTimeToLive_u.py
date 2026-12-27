"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedResetBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetBytesConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
    mothers = (FailedResetBytesFileTimeToLive, FailedResetConfigFileTimeToLive, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed reset bytes config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset bytes config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset bytes config file time to live error"
    }
