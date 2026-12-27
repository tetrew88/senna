"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileTimeToLive
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileTimeToLive, FailedUpdateConfigFileTimeToLive, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed update json config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file time to live error"
    }
