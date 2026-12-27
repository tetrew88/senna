"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileTimeToLive, FailedUpdateConfigFileTimeToLive, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed update bytes config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file time to live error"
    }
